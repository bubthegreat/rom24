# Differential run: `moves_more`

| | |
|---|---|
| Scenario | `moves_more` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git db03958 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 10, 12 |
| Steps | 265, 415 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Walker | 13 / 13 |  | telnet |
| 7 | Walker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Sneaker | 13 / 13 |  | telnet |
| 9 | Sneaker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Onlooka | 13 / 13 |  | telnet |
| 11 | Onlooka: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Saska | 13 / 13 |  | telnet |
| 13 | Saska: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: rngseed 251000 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Walker: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Sneaker: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Onlooka: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Saska: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: advance Walker 51 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: advance Sneaker 51 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: advance Onlooka 20 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 454 / 454 | same |
| 24 | Harnessimp: rngseed 251001 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: transfer Walker 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: transfer Sneaker 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: transfer Onlooka 3111 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: goto 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Walker: open east | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Walker: close east | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: load obj 2015 | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: give misty Walker | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Walker: quaff misty | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Walker: affects | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Sneaker: follow Walker | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 40 | Sneaker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Onlooka: look | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 44 | Sneaker: east | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Sneaker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Sneaker: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: east | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 49 | Harnessimp: west | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 51 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 170 / 170 | same |
| 52 | Harnessimp: rngseed 251002 | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: transfer Walker 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: transfer Sneaker 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: transfer Onlooka 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: set skill Sneaker sneak 100 | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Walker: follow Sneaker | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Sneaker: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Sneaker: north | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Sneaker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 62 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Sneaker: south | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Sneaker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 65 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Walker: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Sneaker: follow Walker | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 70 | Sneaker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 73 | Sneaker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Sneaker: visible | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 77 | Sneaker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Sneaker: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: north | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 82 | Harnessimp: south | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 84 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 183 / 183 | same |
| 86 | Harnessimp: rngseed 251003 | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: transfer Onlooka 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: load mob 1108 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: force bull follow Walker | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 95 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: switch bull | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 99 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 117 / 117 | same |
| 102 | Harnessimp: rngseed 251004 | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: switch bull | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: purge bull | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 115 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: set obj gate v2 8 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Sneaker: follow Walker | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: rngseed 251300 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: rngseed 251301 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: rngseed 251302 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: rngseed 251303 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: rngseed 251304 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: rngseed 251305 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: rngseed 251306 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: rngseed 251307 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: rngseed 251308 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: rngseed 251309 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: rngseed 251310 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: rngseed 251311 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: rngseed 251312 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: rngseed 251313 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: rngseed 251314 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: rngseed 251315 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Walker: look | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22 / 22 | same |
| 188 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Sneaker: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: rngseed 251005 | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: set obj gate v3 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: transfer Onlooka 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: transfer Sneaker 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: transfer Onlooka 2 | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: goto 8699 | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: set obj gate v3 8699 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: transfer Onlooka 8699 | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: transfer Onlooka 2 | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: set obj gate v3 9710 | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: transfer Saska 2 | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Saska: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: transfer Walker 9597 | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: transfer Saska 9597 | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Saska: north | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Saska: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 231 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: transfer Saska 2 | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 742 / 742 | same |
| 234 | Harnessimp: rngseed 251006 | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: transfer Sneaker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: transfer Onlooka 2 | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: set skill Harnessimp curse 100 | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: set char Harnessimp mana 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: restore Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Onlooka: follow Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: rngseed 251600 | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: cast curse Onlooka | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 250 | Onlooka: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Onlooka: affects | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Onlooka: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Onlooka: follow Walker | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Onlooka: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: set obj gate v2 2 | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Onlooka: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: restore Onlooka | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Onlooka: affects | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 484 / 484 | same |
| 265 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Walker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Walker: stock WILL ECHO after 'Give me a password for Walker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Walker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has entered the game.

<<20>>
```

</details>

#### Walker

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Walker (Y/N)? New character.
Give me a password for Walker:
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

### Step 7: `Walker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Sneaker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Sneaker: stock WILL ECHO after 'Give me a password for Sneaker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Sneaker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker has entered the game.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker has entered the game.

<<20>>
```

</details>

#### Sneaker

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Sneaker (Y/N)? New character.
Give me a password for Sneaker:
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
sword mace dagger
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
Walker the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Sneaker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Onlooka`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Onlooka: stock WILL ECHO after 'Give me a password for Onlooka: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Onlooka: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka has entered the game.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka has entered the game.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka has entered the game.

<<20>>
```

</details>

#### Onlooka

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Onlooka (Y/N)? New character.
Give me a password for Onlooka:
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
Sneaker the Pilferer is here.
Walker the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Onlooka: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Saska`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Saska: stock WILL ECHO after 'Give me a password for Saska: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Saska: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska has entered the game.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska has entered the game.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska has entered the game.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska has entered the game.

<<20>>
```

</details>

#### Saska

Same on both (48 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Saska (Y/N)? New character.
Give me a password for Saska:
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
Onlooka the Swordpupil is here.
Sneaker the Pilferer is here.
Walker the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Saska: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Saska

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `Harnessimp: rngseed 251000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 15: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 16: `Walker: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 17: `Sneaker: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 18: `Onlooka: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 19: `Saska: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Saska

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 20: `Harnessimp: advance Walker 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 51.

<<20>>
```

</details>

### Step 21: `Harnessimp: advance Sneaker 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Sneaker

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 51.

<<20>>
```

</details>

### Step 22: `Harnessimp: advance Onlooka 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Onlooka

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 20.

<<20>>
```

</details>

### Step 23: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 454, port 454.
RNG trace: 52882 draws in 14351 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 24: `Harnessimp: rngseed 251001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 25: `Harnessimp: transfer Walker 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 26: `Harnessimp: transfer Sneaker 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.

<<20>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 27: `Harnessimp: transfer Onlooka 3111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Onlooka disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Onlooka

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Road
  The road continues north and south.  A building is just west of here, you
notice a sign on the door.  The park entrance is to the east.
A cityguard stands here.
A cityguard stands here.

<<20>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 28: `Harnessimp: goto 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Sneaker the Assassin Hero is here.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 29: `Walker: open east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already open.

<<20>>
```

</details>

### Step 30: `Walker: close east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The door closes.

<<20>>
```

</details>

### Step 31: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is closed.

<<20>>
```

</details>

### Step 32: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 33: `Harnessimp: load obj 2015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a misty potion!

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a misty potion!

<<20>>
```

</details>

### Step 34: `Harnessimp: give misty Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a misty potion to Walker.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a misty potion.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a misty potion to Walker.

<<20>>
```

</details>

### Step 35: `Walker: quaff misty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walker quaffs a misty potion.
Walker turns translucent.
Walker is surrounded by a pink outline.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
You quaff a misty potion.
You turn translucent.
You are surrounded by a pink outline.

<<20>>
```

</details>

#### Sneaker

Same on both (6 lines).

<details><summary>output</summary>

```text

Walker quaffs a misty potion.
Walker turns translucent.
Walker is surrounded by a pink outline.

<<20>>
```

</details>

### Step 36: `Walker: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: faerie fire    : modifies armor class by 20 for 10 hours
Spell: pass door      : modifies none by 0 for 1 hours

<<20>>
```

</details>

### Step 37: `Sneaker: follow Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Sneaker now follows you.

<<20>>
```

</details>

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Walker.

<<20>>
```

</details>

### Step 38: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves east.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Park Road
  The road continues north and south.  A building is just west of here, you
notice a sign on the door.  The park entrance is to the east.
Onlooka the Knight is here.
A cityguard stands here.
A cityguard stands here.

<<20>>
```

</details>

#### Sneaker

Same on both (6 lines).

<details><summary>output</summary>

```text

Walker leaves east.
You follow Walker.
The door is closed.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

### Step 39: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 40: `Sneaker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 41: `Onlooka: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (8 lines).

<details><summary>output</summary>

```text
Park Road
  The road continues north and south.  A building is just west of here, you
notice a sign on the door.  The park entrance is to the east.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
A cityguard stands here.
A cityguard stands here.

<<20>>
```

</details>

### Step 42: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves west.

<<20>>
```

</details>

### Step 43: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 44: `Sneaker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is closed.

<<20>>
```

</details>

### Step 45: `Sneaker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Sneaker: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker stops following you.

<<20>>
```

</details>

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Walker.

<<20>>
```

</details>

### Step 47: `Harnessimp: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Park Road
  The road continues north and south.  A building is just west of here, you
notice a sign on the door.  The park entrance is to the east.
Onlooka the Knight is here.
A cityguard stands here.
A cityguard stands here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves east.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves east.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has arrived.

<<20>>
```

</details>

### Step 48: `Harnessimp: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `Harnessimp: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has arrived.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has arrived.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves west.

<<20>>
```

</details>

### Step 50: `Harnessimp: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 51: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 170, port 170.
RNG trace: 170 draws in 150 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 52: `Harnessimp: rngseed 251002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 53: `Harnessimp: transfer Walker 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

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

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 54: `Harnessimp: transfer Sneaker 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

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
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 55: `Harnessimp: transfer Onlooka 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Onlooka

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
By the Temple Altar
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

### Step 56: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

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
Sneaker the Assassin Hero is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 57: `Harnessimp: set skill Sneaker sneak 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 58: `Walker: follow Sneaker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Sneaker.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker now follows you.

<<20>>
```

</details>

### Step 59: `Sneaker: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<20>>
```

</details>

### Step 60: `Sneaker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves north.

<<20>>
```

</details>

#### Walker

Same on both (13 lines).

<details><summary>output</summary>

```text

You follow someone.
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Onlooka the Knight is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Onlooka the Knight is here.
(White Aura) A healer is here, selling spells.
Walker has arrived.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

### Step 61: `Sneaker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Sneaker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 62: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 63: `Sneaker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

#### Walker

Same on both (14 lines).

<details><summary>output</summary>

```text
You follow someone.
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

#### Sneaker

Same on both (14 lines).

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
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Walker has arrived.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves south.

<<20>>
```

</details>

### Step 64: `Sneaker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Sneaker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 65: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 66: `Walker: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following someone.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker stops following you.

<<20>>
```

</details>

### Step 67: `Sneaker: follow Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Walker.

<<20>>
```

</details>

### Step 68: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves north.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Onlooka the Knight is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker leaves north.
You follow Walker.
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Onlooka the Knight is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

### Step 69: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 70: `Sneaker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 71: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

#### Walker

Same on both (13 lines).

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
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Sneaker

Same on both (17 lines).

<details><summary>output</summary>

```text

Walker leaves south.
You follow Walker.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves south.

<<20>>
```

</details>

### Step 72: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 73: `Sneaker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 74: `Sneaker: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 75: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker leaves north.
Sneaker leaves north.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Onlooka the Knight is here.
(White Aura) A healer is here, selling spells.
Sneaker has arrived.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker leaves north.
You follow Walker.
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Onlooka the Knight is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

#### Onlooka

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker has arrived.
Sneaker has arrived.

<<20>>
```

</details>

### Step 76: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 77: `Sneaker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sneaker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 78: `Sneaker: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker stops following you.

<<20>>
```

</details>

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Walker.

<<20>>
```

</details>

### Step 79: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly vanish into thin air.

<<20>>
```

</details>

### Step 80: `Harnessimp: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Sneaker the Assassin Hero is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Onlooka the Knight is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 81: `Harnessimp: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 82: `Harnessimp: south`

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

### Step 83: `Harnessimp: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 84: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly fade back into existence.

<<20>>
```

</details>

### Step 85: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 183, port 183.
RNG trace: 275 draws in 238 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 86: `Harnessimp: rngseed 251003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 87: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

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

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 88: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 89: `Harnessimp: transfer Onlooka 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Onlooka arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Onlooka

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

### Step 90: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Sneaker the Assassin Hero is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 91: `Harnessimp: load mob 1108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bull!

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bull!

<<20>>
```

</details>

### Step 92: `Harnessimp: force bull follow Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

A bull now follows you.

<<20>>
```

</details>

### Step 93: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker leaves up.

<<20>>
```

</details>

#### Walker

Same on both (14 lines).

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
Onlooka the Knight is here.
Hassan is here, waiting to dispense some justice.
You can't bring a bull into the city.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves up.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

### Step 94: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 95: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A bull scratches at the ground and lowers his head.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 96: `Harnessimp: switch bull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<80>>
```

</details>

### Step 97: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker leaves up.
You aren't allowed in the city.

<<80>>
```

</details>

#### Walker

Same on both (14 lines).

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
Onlooka the Knight is here.
Hassan is here, waiting to dispense some justice.
You can't bring a bull into the city.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves up.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

### Step 98: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 99: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 100: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A bull scratches at the ground and lowers his head.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 101: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 117, port 117.
RNG trace: 119 draws in 99 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 102: `Harnessimp: rngseed 251004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 103: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<20>>
```

</details>

### Step 104: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 105: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 106: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 107: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 108: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
You can't bring a bull into the city.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.

<<20>>
```

</details>

### Step 109: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
A bull scratches at the ground and lowers his head.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<20>>
```

</details>

### Step 110: `Harnessimp: switch bull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<80>>
```

</details>

### Step 111: `Harnessimp: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Something prevents you from leaving...

<<80>>
```

</details>

### Step 112: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 113: `Harnessimp: purge bull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp purges a bull.
A bull stops following you.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges a bull.

<<20>>
```

</details>

### Step 114: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21, port 21.
RNG trace: 21 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 115: `Harnessimp: goto 2`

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
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Sneaker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 116: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 117: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 118: `Harnessimp: set obj gate v2 8`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 119: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 120: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<20>>
```

</details>

### Step 121: `Sneaker: follow Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker now follows you.

<<20>>
```

</details>

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Walker.

<<20>>
```

</details>

### Step 122: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Sneaker the Assassin Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.

<<20>>
```

</details>

### Step 123: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 124: `Harnessimp: rngseed 251300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251300.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 125: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 126: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 127: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 128: `Harnessimp: rngseed 251301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251301.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 129: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 130: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 131: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 132: `Harnessimp: rngseed 251302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251302.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 133: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 134: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 135: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 136: `Harnessimp: rngseed 251303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251303.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 137: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 138: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 139: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 140: `Harnessimp: rngseed 251304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251304.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 141: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 142: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 143: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 144: `Harnessimp: rngseed 251305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251305.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 145: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Task 10: GATE_BUGGY's 5% branch on the follower's own roll (act_enter.c 108-109, by 190-191): with seed 251305 (try 6) stock sent Sneaker to get_random_room, not to 3054.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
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

#### Sneaker

Same on both (11 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
On the Plains
  You stand on an open expanse of grass extending in all directions. To
the south of you stand the might northern gates of New Thalos. East
and west of you the grassy fields continue and north, in the distance,
you see a line of trees.

<<20>>
```

</details>

### Step 146: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 147: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 148: `Harnessimp: rngseed 251306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251306.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 149: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 150: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 151: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 152: `Harnessimp: rngseed 251307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251307.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 154: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 155: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 156: `Harnessimp: rngseed 251308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251308.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 157: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 158: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 159: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 160: `Harnessimp: rngseed 251309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251309.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<20>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 162: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 163: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29>>
```

</details>

### Step 164: `Harnessimp: rngseed 251310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251310.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 165: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<30>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<29>>
```

</details>

### Step 166: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<29>>
```

</details>

### Step 167: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29>>
```

</details>

### Step 168: `Harnessimp: rngseed 251311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251311.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 169: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<30>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<29>>
```

</details>

### Step 170: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<29>>
```

</details>

### Step 171: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29>>
```

</details>

### Step 172: `Harnessimp: rngseed 251312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251312.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 173: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<30>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<29>>
```

</details>

### Step 174: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<29>>
```

</details>

### Step 175: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29>>
```

</details>

### Step 176: `Harnessimp: rngseed 251313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251313.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 177: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<30>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<29>>
```

</details>

### Step 178: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<29>>
```

</details>

### Step 179: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29>>
```

</details>

### Step 180: `Harnessimp: rngseed 251314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251314.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 181: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Sneaker has arrived through a shimmering gate.

<<30>>
```

</details>

#### Sneaker

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<29>>
```

</details>

### Step 182: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<29>>
```

</details>

### Step 183: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29>>
```

</details>

### Step 184: `Harnessimp: rngseed 251315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251315.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 185: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Task 10: GATE_BUGGY's 5% branch (act_enter.c 108-109): with seed 251315 (try 16) stock sent Walker to get_random_room, not to 3054.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Sneaker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
The end of the guarded hall
  You are at the end of the hall. Colored doors line the walls to the north. To
your west, you see a brown door. To your east, you see a grey door. The hall
itself leads north back along the rows of doors.

<<30>>
```

</details>

#### Sneaker

Same on both (14 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.

<<29>>
```

</details>

### Step 186: `Walker: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The end of the guarded hall
  You are at the end of the hall. Colored doors line the walls to the north. To
your west, you see a brown door. To your east, you see a grey door. The hall
itself leads north back along the rows of doors.

<<30>>
```

</details>

### Step 187: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22, port 22.
RNG trace: 948 draws in 868 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 188: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.

<<30>>
```

</details>

### Step 189: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29>>
```

</details>

### Step 190: `Sneaker: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker stops following you.

<<30>>
```

</details>

#### Sneaker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Walker.

<<29>>
```

</details>

### Step 191: `Harnessimp: rngseed 251005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 192: `Harnessimp: goto 2`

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
     A shimmering black gate rises from the ground, leading to parts unknown.
Sneaker the Assassin Hero is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<30>>
```

</details>

#### Sneaker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<29>>
```

</details>

### Step 193: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 194: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 195: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 196: `Harnessimp: set obj gate v3 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 197: `Harnessimp: transfer Onlooka 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Onlooka

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.

<<26>>
```

</details>

### Step 198: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Onlooka the Knight is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived through a shimmering gate.

<<26>>
```

</details>

### Step 199: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<26>>
```

</details>

### Step 200: `Harnessimp: transfer Sneaker 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.

<<30>>
```

</details>

#### Sneaker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Onlooka the Knight is here.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<26>>
```

</details>

### Step 201: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
A shimmering gate doesn't seem to go anywhere.

<<30>>
```

</details>

### Step 202: `Harnessimp: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Sneaker the Assassin Hero is here.
Onlooka the Knight is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp steps into a shimmering gate.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has arrived through a shimmering gate.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has arrived through a shimmering gate.

<<26>>
```

</details>

### Step 203: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<26>>
```

</details>

### Step 204: `Harnessimp: transfer Onlooka 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Onlooka arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka disappears in a mushroom cloud.

<<29>>
```

</details>

#### Onlooka

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<26>>
```

</details>

### Step 205: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Onlooka the Knight is here.
Harnessimp the Swordpupil is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Sneaker arrives from a puff of smoke.

<<26>>
```

</details>

### Step 206: `Harnessimp: goto 8699`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Void
  You are suspended in cool electric space above a translucent plain.  You feel
synesthesia invading your nerves and reshuffling your senses.  The sky is the
same obsidian color as the ground and you can't find a horizon.
The keeper of the Morris equipment is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<26>>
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

### Step 208: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Sneaker the Assassin Hero is here.
Onlooka the Knight is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<26>>
```

</details>

### Step 209: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 210: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 211: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 212: `Harnessimp: set obj gate v3 8699`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 213: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
The Void
  You are suspended in cool electric space above a translucent plain.  You feel
synesthesia invading your nerves and reshuffling your senses.  The sky is the
same obsidian color as the ground and you can't find a horizon.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.

<<26>>
```

</details>

### Step 214: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.
Onlooka the Knight is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<26>>
```

</details>

### Step 215: `Harnessimp: transfer Onlooka 8699`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Onlooka disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka disappears in a mushroom cloud.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka disappears in a mushroom cloud.

<<29>>
```

</details>

#### Onlooka

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Void
  You are suspended in cool electric space above a translucent plain.  You feel
synesthesia invading your nerves and reshuffling your senses.  The sky is the
same obsidian color as the ground and you can't find a horizon.

<<26>>
```

</details>

### Step 216: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
A shimmering gate doesn't seem to go anywhere.

<<30>>
```

</details>

### Step 217: `Harnessimp: transfer Onlooka 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Onlooka arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<26>>
```

</details>

### Step 218: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 219: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `Harnessimp: set obj gate v3 9710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 222: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
A shimmering gate doesn't seem to go anywhere.

<<30>>
```

</details>

### Step 223: `Harnessimp: transfer Saska 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Saska arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska arrives from a puff of smoke.

<<26>>
```

</details>

#### Saska

Same on both (14 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Onlooka the Knight is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

### Step 224: `Saska: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Saska

Same on both (3 lines).

<details><summary>output</summary>

```text
A shimmering gate doesn't seem to go anywhere.

<<20>>
```

</details>

### Step 225: `Harnessimp: transfer Walker 9597`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Naazgul's Room
  Three Rings for the Elven-kings under the sky,
  Seven for the Dwarf-lords in their halls of stone,
Nine for Mortal Men doomed to die,
  One for the Dark Lord on his Dark Throne
In the Land of Mordor where Shadows lie.
  One ring to rule them all, One ring to find them,
  One ring to bring them all and in the darkness bind them
In the Land of Mordor where the Shadows lie.

If I have to explain, you wouldn't understand.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<26>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 226: `Harnessimp: transfer Saska 9597`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Saska disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska disappears in a mushroom cloud.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska disappears in a mushroom cloud.

<<26>>
```

</details>

#### Saska

Same on both (16 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Naazgul's Room
  Three Rings for the Elven-kings under the sky,
  Seven for the Dwarf-lords in their halls of stone,
Nine for Mortal Men doomed to die,
  One for the Dark Lord on his Dark Throne
In the Land of Mordor where Shadows lie.
  One ring to rule them all, One ring to find them,
  One ring to bring them all and in the darkness bind them
In the Land of Mordor where the Shadows lie.

If I have to explain, you wouldn't understand.
(Translucent) (Pink Aura) Walker the Knight Hero is here.

<<20>>
```

</details>

### Step 227: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
That room is private right now.

<<30>>
```

</details>

### Step 228: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 229: `Saska: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Saska leaves north.

<<30>>
```

</details>

#### Saska

Same on both (17 lines).

<details><summary>output</summary>

```text
Saska's Library
  Fine, golden dust swirls and then settles as you enter Saska's
library. Leatherbound volumes of Shakespeare rest next to paperbacks by
Tom Robbins, and Toni Morrison's _Sula_ is open on the striking table: an
antique birdbath of polished blond wood, with glass set over the waterwell
to give the appearance of a perfectly still pool.  Trinkets, lightly
lifted from the mantles of the wealthy whose chimneys she cleaned, line
the windowsills and create space between the different sections of books.
A crystal oil lamp seems to float on the table; a piece of paper on the
wall, written in Saska's own lingering script, reads: "For what is your friend
that you would seek him with hours to kill?  Seek him always with hours to
live.  --Kahlil Gibran."
    A cat purrs somewhere, though you cannot see the source, and you feel
yourself tugged into the softened space. Have a seat in one of the enormous
papasan chairs, and choose a title that strikes you.

<<20>>
```

</details>

### Step 230: `Saska: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Saska

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 231: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Onlooka the Knight is here.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<26>>
```

</details>

### Step 232: `Harnessimp: transfer Saska 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Saska arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Saska arrives from a puff of smoke.

<<26>>
```

</details>

#### Saska

Same on both (14 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Onlooka the Knight is here.
Harnessimp the Swordpupil is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

### Step 233: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 742, port 742.
RNG trace: 742 draws in 667 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 234: `Harnessimp: rngseed 251006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 235: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Saska the Swordpupil is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Onlooka the Knight is here.
Sneaker the Assassin Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<30>>
```

</details>

#### Sneaker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<29>>
```

</details>

#### Onlooka

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<26>>
```

</details>

#### Saska

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 236: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (14 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Harnessimp the Swordpupil is here.
Saska the Swordpupil is here.
Onlooka the Knight is here.
Sneaker the Assassin Hero is here.

<<30>>
```

</details>

#### Sneaker

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.

<<26>>
```

</details>

#### Saska

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.

<<20>>
```

</details>

### Step 237: `Harnessimp: transfer Sneaker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (14 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.
Saska the Swordpupil is here.
Onlooka the Knight is here.

<<29>>
```

</details>

#### Onlooka

Same on both (5 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.

<<26>>
```

</details>

#### Saska

Same on both (5 lines).

<details><summary>output</summary>

```text

Sneaker disappears in a mushroom cloud.
Sneaker arrives from a puff of smoke.

<<20>>
```

</details>

### Step 238: `Harnessimp: transfer Onlooka 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Onlooka disappears in a mushroom cloud.
Onlooka arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

Onlooka disappears in a mushroom cloud.
Onlooka arrives from a puff of smoke.

<<30>>
```

</details>

#### Sneaker

Same on both (5 lines).

<details><summary>output</summary>

```text

Onlooka disappears in a mushroom cloud.
Onlooka arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (14 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Sneaker the Assassin Hero is here.
(Translucent) (Pink Aura) Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.
Saska the Swordpupil is here.

<<26>>
```

</details>

#### Saska

Same on both (5 lines).

<details><summary>output</summary>

```text

Onlooka disappears in a mushroom cloud.
Onlooka arrives from a puff of smoke.

<<20>>
```

</details>

### Step 239: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 240: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 241: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 242: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 243: `Harnessimp: set skill Harnessimp curse 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 244: `Harnessimp: set char Harnessimp mana 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 245: `Harnessimp: restore Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 246: `Onlooka: follow Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Onlooka now follows you.

<<20>>
```

</details>

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Harnessimp.

<<26>>
```

</details>

### Step 247: `Harnessimp: rngseed 251600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 251600.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 248: `Harnessimp: cast curse Onlooka`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Onlooka looks very uncomfortable.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'curse'.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'judifgz'.

<<29>>
```

</details>

#### Onlooka

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'curse'.
You feel unclean.

<<26>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'curse'.

<<20>>
```

</details>

### Step 249: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 250: `Onlooka: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Onlooka stops following you.

<<20>>
```

</details>

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Harnessimp.

<<26>>
```

</details>

### Step 251: `Onlooka: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (5 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: curse          : modifies save vs spell by 5 for 90 hours
                      : modifies hit roll by -5 for 90 hours

<<26>>
```

</details>

### Step 252: `Onlooka: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
Something prevents you from leaving...

<<26>>
```

</details>

### Step 253: `Onlooka: follow Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka now follows you.

<<30>>
```

</details>

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Walker.

<<26>>
```

</details>

### Step 254: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.

<<29>>
```

</details>

#### Onlooka

Same on both (6 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
Something prevents you from leaving...

<<26>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.

<<20>>
```

</details>

### Step 255: `Onlooka: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Onlooka stops following you.

<<30>>
```

</details>

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Walker.

<<26>>
```

</details>

### Step 256: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (14 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A shimmering black gate rises from the ground, leading to parts unknown.
Onlooka the Knight is here.
Sneaker the Assassin Hero is here.
Harnessimp the Swordpupil is here.
Saska the Swordpupil is here.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<29>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<26>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker arrives from a puff of smoke.

<<20>>
```

</details>

### Step 257: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 258: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Harnessimp: set obj gate v2 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 260: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 261: `Onlooka: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Onlooka steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka steps into a shimmering gate.

<<30>>
```

</details>

#### Sneaker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka steps into a shimmering gate.

<<29>>
```

</details>

#### Onlooka

Same on both (11 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.

<<26>>
```

</details>

#### Saska

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka steps into a shimmering gate.

<<20>>
```

</details>

### Step 262: `Harnessimp: restore Onlooka`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<225>>
```

</details>

### Step 263: `Onlooka: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<225>>
```

</details>

### Step 264: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 484, port 484.
RNG trace: 730 draws in 659 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 265: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 728 draws in 675 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
