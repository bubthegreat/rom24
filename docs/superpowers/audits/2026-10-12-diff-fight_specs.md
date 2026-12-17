# Differential run: `fight_specs`

| | |
|---|---|
| Scenario | `fight_specs` |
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
| Steps | 1090, 3761 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Brawlo | 13 / 13 |  | telnet |
| 7 | Brawlo: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Magpie | 13 / 13 |  | telnet |
| 9 | Magpie: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 142000 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: advance Brawlo 10 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: set skill Brawlo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: set char Brawlo hp 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 31 / 31 | same |
| 19 | Harnessimp: set skill Harnessimp all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: set char Harnessimp mana 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: restore Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: transfer Magpie | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: advance Magpie 30 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: set skill Magpie all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: set char Magpie hp 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: set char Magpie mana 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: restore Magpie | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Magpie: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: rngseed 142001 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: cast 'charm person' Magpie | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 32 | Magpie: wake | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: stat char Magpie | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: rngseed 142002 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: order Magpie cast 'magic missile' foe | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: wait_out | 5 (prompt) / 5 (prompt) |  | same |
| 41 | Magpie: wait_out | 8 (prompt) / 8 (prompt) |  | same |
| 42 | step 11 | 11 / 11 |  | same |
| 43 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 75 / 75 | same |
| 44 | step 11 | 11 / 11 |  | same |
| 45 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 91 / 91 | same |
| 46 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: stat char Magpie | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 110 / 110 | same |
| 50 | Harnessimp: rngseed 142003 | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: order Magpie cast 'magic missile' Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 53 | Magpie: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 55 | Harnessimp: nofollow | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: nofollow | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: stat char Magpie | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: rngseed 142004 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: force foe sleep | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: rngseed 142005 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: cast 'charm person' foe | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 67 | Harnessimp: rngseed 142006 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: cast 'charm person' foe | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 70 | Harnessimp: switch foe | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: wake | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: cast 'magic missile' Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: nofollow | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: nofollow | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 41 / 41 | same |
| 81 | Magpie: quit | 1 (closed) / 1 (closed) |  | same |
| 82 | Harnessimp: rngseed 142007 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: load mob 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: string char sorcerer name foe sorcerer | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 88 | step 11 | 11 / 11 |  | same |
| 89 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 92 / 92 | same |
| 90 | step 11 | 11 / 11 |  | same |
| 91 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 135 / 135 | same |
| 92 | step 11 | 11 / 11 |  | same |
| 93 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 224 / 224 | same |
| 94 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 224 / 224 | same |
| 96 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 224 / 224 | same |
| 104 | Harnessimp: rngseed 142008 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: load mob 2203 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: string char mage name foe mage | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 110 | step 11 | 11 / 11 |  | same |
| 111 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 104 / 104 | same |
| 112 | step 11 | 11 / 11 |  | same |
| 113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 147 / 147 | same |
| 114 | step 11 | 11 / 11 |  | same |
| 115 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 186 / 186 | same |
| 116 | step 11 | 11 / 11 |  | same |
| 117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 235 / 235 | same |
| 118 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 235 / 235 | same |
| 120 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 235 / 235 | same |
| 128 | Harnessimp: rngseed 142009 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: load mob 7201 | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: string char senior name foe senior | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 134 | step 11 | 11 / 11 |  | same |
| 135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 73 / 73 | same |
| 136 | step 11 | 11 / 11 |  | same |
| 137 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 112 / 112 | same |
| 138 | step 11 | 11 / 11 |  | same |
| 139 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 151 / 151 | same |
| 140 | step 11 | 11 / 11 |  | same |
| 141 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 142 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 144 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 152 | Harnessimp: rngseed 142010 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: load mob 9202 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: string char cyclops name foe cyclops | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 158 | step 11 | 11 / 11 |  | same |
| 159 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 114 / 114 | same |
| 160 | step 11 | 11 / 11 |  | same |
| 161 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 164 / 164 | same |
| 162 | step 11 | 11 / 11 |  | same |
| 163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 207 / 207 | same |
| 164 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 207 / 207 | same |
| 166 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 207 / 207 | same |
| 174 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: rngseed 142011 | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: load mob 3405 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: string char priest name foe priest | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 181 | step 11 | 11 / 11 |  | same |
| 182 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 183 | step 11 | 11 / 11 |  | same |
| 184 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 116 / 116 | same |
| 185 | step 11 | 11 / 11 |  | same |
| 186 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 150 / 150 | same |
| 187 | step 11 | 11 / 11 |  | same |
| 188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 223 / 223 | same |
| 189 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 223 / 223 | same |
| 191 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 248 / 248 | same |
| 199 | Harnessimp: rngseed 142012 | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: load mob 7042 | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: string char naga name foe naga | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 205 | step 11 | 11 / 11 |  | same |
| 206 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 85 / 85 | same |
| 207 | step 11 | 11 / 11 |  | same |
| 208 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 106 / 106 | same |
| 209 | step 11 | 11 / 11 |  | same |
| 210 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 150 / 150 | same |
| 211 | step 11 | 11 / 11 |  | same |
| 212 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 205 / 205 | same |
| 213 | step 11 | 11 / 11 |  | same |
| 214 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 250 / 250 | same |
| 215 | step 11 | 11 / 11 |  | same |
| 216 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 268 / 268 | same |
| 217 | step 11 | 11 / 11 |  | same |
| 218 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 319 / 319 | same |
| 219 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 319 / 319 | same |
| 221 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 342 / 342 | same |
| 229 | Harnessimp: rngseed 142013 | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: load mob 3404 | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: string char vampire name foe vampire | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 235 | step 11 | 11 / 11 |  | same |
| 236 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 125 / 125 | same |
| 237 | step 11 | 11 / 11 |  | same |
| 238 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 171 / 171 | same |
| 239 | step 11 | 11 / 11 |  | same |
| 240 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 241 | step 11 | 11 / 11 |  | same |
| 242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 250 / 250 | same |
| 243 | step 11 | 11 / 11 |  | same |
| 244 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 301 / 301 | same |
| 245 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 301 / 301 | same |
| 247 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 330 / 330 | same |
| 255 | Harnessimp: rngseed 142014 | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: load mob 2014 | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: string char necromancer name foe necromancer | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 261 | step 11 | 11 / 11 |  | same |
| 262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 76 / 76 | same |
| 263 | step 11 | 11 / 11 |  | same |
| 264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 106 / 106 | same |
| 265 | step 11 | 11 / 11 |  | same |
| 266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 154 / 154 | same |
| 267 | step 11 | 11 / 11 |  | same |
| 268 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 217 / 217 | same |
| 269 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 217 / 217 | same |
| 271 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 241 / 241 | same |
| 279 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: rngseed 142015 | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: load mob 7041 | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: string char hag name foe hag | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 286 | step 11 | 11 / 11 |  | same |
| 287 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 89 / 89 | same |
| 288 | step 11 | 11 / 11 |  | same |
| 289 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 110 / 110 | same |
| 290 | step 11 | 11 / 11 |  | same |
| 291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 154 / 154 | same |
| 292 | step 11 | 11 / 11 |  | same |
| 293 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 199 / 199 | same |
| 294 | step 11 | 11 / 11 |  | same |
| 295 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 250 / 250 | same |
| 296 | step 11 | 11 / 11 |  | same |
| 297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 275 / 275 | same |
| 298 | step 11 | 11 / 11 |  | same |
| 299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 317 / 317 | same |
| 300 | step 11 | 11 / 11 |  | same |
| 301 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 365 / 365 | same |
| 302 | step 11 | 11 / 11 |  | same |
| 303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 413 / 413 | same |
| 304 | step 11 | 11 / 11 |  | same |
| 305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 439 / 439 | same |
| 306 | step 11 | 11 / 11 |  | same |
| 307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 481 / 481 | same |
| 308 | step 11 | 11 / 11 |  | same |
| 309 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 521 / 521 | same |
| 310 | step 11 | 11 / 11 |  | same |
| 311 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 573 / 573 | same |
| 312 | step 11 | 11 / 11 |  | same |
| 313 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 596 / 596 | same |
| 314 | step 11 | 11 / 11 |  | same |
| 315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 633 / 633 | same |
| 316 | step 11 | 11 / 11 |  | same |
| 317 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 684 / 684 | same |
| 318 | step 11 | 11 / 11 |  | same |
| 319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 733 / 733 | same |
| 320 | step 11 | 11 / 11 |  | same |
| 321 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 761 / 761 | same |
| 322 | step 11 | 11 / 11 |  | same |
| 323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 828 / 828 | same |
| 324 | step 11 | 11 / 11 |  | same |
| 325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 874 / 874 | same |
| 326 | step 11 | 11 / 11 |  | same |
| 327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 925 / 925 | same |
| 328 | step 11 | 11 / 11 |  | same |
| 329 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 942 / 942 | same |
| 330 | step 11 | 11 / 11 |  | same |
| 331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 992 / 992 | same |
| 332 | step 11 | 11 / 11 |  | same |
| 333 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1042 / 1042 | same |
| 334 | step 11 | 11 / 11 |  | same |
| 335 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1094 / 1094 | same |
| 336 | step 11 | 11 / 11 |  | same |
| 337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1111 / 1111 | same |
| 338 | step 11 | 11 / 11 |  | same |
| 339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1157 / 1157 | same |
| 340 | step 11 | 11 / 11 |  | same |
| 341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1208 / 1208 | same |
| 342 | step 11 | 11 / 11 |  | same |
| 343 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1256 / 1256 | same |
| 344 | step 11 | 11 / 11 |  | same |
| 345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1272 / 1272 | same |
| 346 | step 11 | 11 / 11 |  | same |
| 347 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1324 / 1324 | same |
| 348 | step 11 | 11 / 11 |  | same |
| 349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1369 / 1369 | same |
| 350 | step 11 | 11 / 11 |  | same |
| 351 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1415 / 1415 | same |
| 352 | step 11 | 11 / 11 |  | same |
| 353 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1438 / 1438 | same |
| 354 | step 11 | 11 / 11 |  | same |
| 355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1482 / 1482 | same |
| 356 | step 11 | 11 / 11 |  | same |
| 357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1529 / 1529 | same |
| 358 | step 11 | 11 / 11 |  | same |
| 359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1577 / 1577 | same |
| 360 | step 11 | 11 / 11 |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1596 / 1596 | same |
| 362 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1659 / 1659 | same |
| 364 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1659 / 1659 | same |
| 372 | Harnessimp: rngseed 142016 | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: load mob 8006 | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: string char judge name foe judge | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 378 | step 11 | 11 / 11 |  | same |
| 379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 89 / 89 | same |
| 380 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 89 / 89 | same |
| 382 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 114 / 114 | same |
| 390 | Harnessimp: rngseed 142017 | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: load mob 7040 | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: string char dragon name foe dragon | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 396 | step 11 | 11 / 11 |  | same |
| 397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 120 / 120 | same |
| 398 | step 11 | 11 / 11 |  | same |
| 399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 172 / 172 | same |
| 400 | step 11 | 11 / 11 |  | same |
| 401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 192 / 192 | same |
| 402 | step 11 | 11 / 11 |  | same |
| 403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 241 / 241 | same |
| 404 | step 11 | 11 / 11 |  | same |
| 405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 290 / 290 | same |
| 406 | step 11 | 11 / 11 |  | same |
| 407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 418 / 418 | same |
| 408 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 418 / 418 | same |
| 410 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Brawlo: get sword | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 418 / 418 | same |
| 420 | Harnessimp: rngseed 142018 | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: load mob 4150 | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: string char blue name foe blue | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 426 | step 11 | 11 / 11 |  | same |
| 427 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 94 / 94 | same |
| 428 | step 11 | 11 / 11 |  | same |
| 429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 115 / 115 | same |
| 430 | step 11 | 11 / 11 |  | same |
| 431 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 168 / 168 | same |
| 432 | step 11 | 11 / 11 |  | same |
| 433 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 241 / 241 | same |
| 434 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 241 / 241 | same |
| 436 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 241 / 241 | same |
| 444 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: rngseed 142019 | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: load mob 4152 | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: string char green name foe green | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 451 | step 11 | 11 / 11 |  | same |
| 452 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 453 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 455 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 463 | Harnessimp: rngseed 142020 | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: load mob 4153 | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: string char white name foe white | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 469 | step 11 | 11 / 11 |  | same |
| 470 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 73 / 73 | same |
| 471 | step 11 | 11 / 11 |  | same |
| 472 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 135 / 135 | same |
| 473 | step 11 | 11 / 11 |  | same |
| 474 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 183 / 183 | same |
| 475 | step 11 | 11 / 11 |  | same |
| 476 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 255 / 255 | same |
| 477 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 255 / 255 | same |
| 479 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 255 / 255 | same |
| 487 | Harnessimp: rngseed 142021 | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: load mob 4154 | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: string char black name foe black | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 493 | step 11 | 11 / 11 |  | same |
| 494 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 85 / 85 | same |
| 495 | step 11 | 11 / 11 |  | same |
| 496 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 136 / 136 | same |
| 497 | step 11 | 11 / 11 |  | same |
| 498 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 193 / 193 | same |
| 499 | step 11 | 11 / 11 |  | same |
| 500 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 238 / 238 | same |
| 501 | step 11 | 11 / 11 |  | same |
| 502 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 274 / 274 | same |
| 503 | step 11 | 11 / 11 |  | same |
| 504 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 335 / 335 | same |
| 505 | step 11 | 11 / 11 |  | same |
| 506 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 412 / 412 | same |
| 507 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 412 / 412 | same |
| 509 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 438 / 438 | same |
| 517 | Harnessimp: rngseed 142022 | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: load mob 7043 | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: string char basilisk name foe basilisk | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 523 | step 11 | 11 / 11 |  | same |
| 524 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 525 | step 11 | 11 / 11 |  | same |
| 526 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 116 / 116 | same |
| 527 | step 11 | 11 / 11 |  | same |
| 528 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 182 / 182 | same |
| 529 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 182 / 182 | same |
| 531 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 209 / 209 | same |
| 539 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: rngseed 142023 | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: load mob 9235 | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: string char rainbow name foe rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 546 | step 11 | 11 / 11 |  | same |
| 547 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 548 | step 11 | 11 / 11 |  | same |
| 549 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 144 / 144 | same |
| 550 | step 11 | 11 / 11 |  | same |
| 551 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 163 / 163 | same |
| 552 | step 11 | 11 / 11 |  | same |
| 553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 224 / 224 | same |
| 554 | step 11 | 11 / 11 |  | same |
| 555 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 300 / 300 | same |
| 556 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 325 / 325 | same |
| 558 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 353 / 353 | same |
| 566 | Harnessimp: rngseed 142024 | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: load mob 7006 | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: string char snake name foe snake | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 572 | step 11 | 11 / 11 |  | same |
| 573 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 70 / 70 | same |
| 574 | step 11 | 11 / 11 |  | same |
| 575 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 90 / 90 | same |
| 576 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 123 / 123 | same |
| 578 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 123 / 123 | same |
| 586 | Harnessimp: rngseed 142025 | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: load mob 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: string char sorcerer name foe sorcerer | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 592 | step 11 | 11 / 11 |  | same |
| 593 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 61 / 61 | same |
| 594 | Harnessimp: switch foe | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: cast teleport | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 598 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 600 | step 11 | 11 / 11 |  | same |
| 601 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 140 / 140 | same |
| 602 | step 11 | 11 / 11 |  | same |
| 603 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 168 / 168 | same |
| 604 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: stat char foe | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 168 / 168 | same |
| 608 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 616 | Harnessimp: rngseed 142026 | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: load mob 3063 | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: string char vagabond name foe vagabond | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: switch foe | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: dirt | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 43 / 43 | same |
| 630 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 68 / 68 | same |
| 638 | Harnessimp: flag char Brawlo plr killer | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: rngseed 142027 | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 646 | step 11 | 11 / 11 |  | same |
| 647 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 89 / 89 | same |
| 648 | step 11 | 11 / 11 |  | same |
| 649 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 135 / 135 | same |
| 650 | step 11 | 11 / 11 |  | same |
| 651 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 188 / 188 | same |
| 652 | step 11 | 11 / 11 |  | same |
| 653 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 219 / 219 | same |
| 654 | step 11 | 11 / 11 |  | same |
| 655 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 262 / 262 | same |
| 656 | step 11 | 11 / 11 |  | same |
| 657 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 315 / 315 | same |
| 658 | step 11 | 11 / 11 |  | same |
| 659 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 364 / 364 | same |
| 660 | step 11 | 11 / 11 |  | same |
| 661 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 393 / 393 | same |
| 662 | step 11 | 11 / 11 |  | same |
| 663 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 443 / 443 | same |
| 664 | step 11 | 11 / 11 |  | same |
| 665 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 486 / 486 | same |
| 666 | step 11 | 11 / 11 |  | same |
| 667 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 538 / 538 | same |
| 668 | step 11 | 11 / 11 |  | same |
| 669 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 564 / 564 | same |
| 670 | step 11 | 11 / 11 |  | same |
| 671 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 615 / 615 | same |
| 672 | step 11 | 11 / 11 |  | same |
| 673 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 661 / 661 | same |
| 674 | step 11 | 11 / 11 |  | same |
| 675 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 714 / 714 | same |
| 676 | step 11 | 11 / 11 |  | same |
| 677 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 735 / 735 | same |
| 678 | step 11 | 11 / 11 |  | same |
| 679 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 783 / 783 | same |
| 680 | step 11 | 11 / 11 |  | same |
| 681 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 845 / 845 | same |
| 682 | step 11 | 11 / 11 |  | same |
| 683 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 891 / 891 | same |
| 684 | step 11 | 11 / 11 |  | same |
| 685 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 917 / 917 | same |
| 686 | step 11 | 11 / 11 |  | same |
| 687 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 962 / 962 | same |
| 688 | step 11 | 11 / 11 |  | same |
| 689 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1015 / 1015 | same |
| 690 | step 11 | 11 / 11 |  | same |
| 691 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1057 / 1057 | same |
| 692 | step 11 | 11 / 11 |  | same |
| 693 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1094 / 1094 | same |
| 694 | step 11 | 11 / 11 |  | same |
| 695 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1151 / 1151 | same |
| 696 | Harnessimp: pardon Brawlo killer | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1151 / 1151 | same |
| 699 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1189 / 1189 | same |
| 707 | Harnessimp: flag char Brawlo plr thief | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: rngseed 142028 | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 715 | step 11 | 11 / 11 |  | same |
| 716 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 72 / 72 | same |
| 717 | step 11 | 11 / 11 |  | same |
| 718 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 122 / 122 | same |
| 719 | step 11 | 11 / 11 |  | same |
| 720 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 172 / 172 | same |
| 721 | step 11 | 11 / 11 |  | same |
| 722 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 192 / 192 | same |
| 723 | step 11 | 11 / 11 |  | same |
| 724 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 243 / 243 | same |
| 725 | step 11 | 11 / 11 |  | same |
| 726 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 295 / 295 | same |
| 727 | step 11 | 11 / 11 |  | same |
| 728 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 349 / 349 | same |
| 729 | step 11 | 11 / 11 |  | same |
| 730 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 375 / 375 | same |
| 731 | step 11 | 11 / 11 |  | same |
| 732 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 428 / 428 | same |
| 733 | step 11 | 11 / 11 |  | same |
| 734 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 477 / 477 | same |
| 735 | step 11 | 11 / 11 |  | same |
| 736 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 535 / 535 | same |
| 737 | step 11 | 11 / 11 |  | same |
| 738 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 555 / 555 | same |
| 739 | step 11 | 11 / 11 |  | same |
| 740 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 608 / 608 | same |
| 741 | step 11 | 11 / 11 |  | same |
| 742 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 661 / 661 | same |
| 743 | step 11 | 11 / 11 |  | same |
| 744 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 706 / 706 | same |
| 745 | step 11 | 11 / 11 |  | same |
| 746 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 721 / 721 | same |
| 747 | step 11 | 11 / 11 |  | same |
| 748 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 766 / 766 | same |
| 749 | step 11 | 11 / 11 |  | same |
| 750 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 823 / 823 | same |
| 751 | step 11 | 11 / 11 |  | same |
| 752 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 882 / 882 | same |
| 753 | step 11 | 11 / 11 |  | same |
| 754 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 898 / 898 | same |
| 755 | step 11 | 11 / 11 |  | same |
| 756 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 952 / 952 | same |
| 757 | step 11 | 11 / 11 |  | same |
| 758 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 993 / 993 | same |
| 759 | step 11 | 11 / 11 |  | same |
| 760 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1046 / 1046 | same |
| 761 | step 11 | 11 / 11 |  | same |
| 762 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1071 / 1071 | same |
| 763 | step 11 | 11 / 11 |  | same |
| 764 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1127 / 1127 | same |
| 765 | Harnessimp: pardon Brawlo thief | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1127 / 1127 | same |
| 768 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1157 / 1157 | same |
| 776 | Harnessimp: flag char Brawlo plr killer | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: rngseed 142029 | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: load mob 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: string char hassan name foe hassan | 1 (prompt) / 1 (prompt) |  | same |
| 781 | step 11 | 11 / 11 |  | same |
| 782 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 783 | step 11 | 11 / 11 |  | same |
| 784 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 178 / 178 | same |
| 785 | step 11 | 11 / 11 |  | same |
| 786 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 230 / 230 | same |
| 787 | step 11 | 11 / 11 |  | same |
| 788 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 307 / 307 | same |
| 789 | step 11 | 11 / 11 |  | same |
| 790 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 368 / 368 | same |
| 791 | step 11 | 11 / 11 |  | same |
| 792 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 432 / 432 | same |
| 793 | step 11 | 11 / 11 |  | same |
| 794 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 483 / 483 | same |
| 795 | step 11 | 11 / 11 |  | same |
| 796 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 536 / 536 | same |
| 797 | step 11 | 11 / 11 |  | same |
| 798 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 604 / 604 | same |
| 799 | step 11 | 11 / 11 |  | same |
| 800 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 669 / 669 | same |
| 801 | step 11 | 11 / 11 |  | same |
| 802 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 699 / 699 | same |
| 803 | step 11 | 11 / 11 |  | same |
| 804 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 758 / 758 | same |
| 805 | step 11 | 11 / 11 |  | same |
| 806 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 827 / 827 | same |
| 807 | step 11 | 11 / 11 |  | same |
| 808 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 891 / 891 | same |
| 809 | step 11 | 11 / 11 |  | same |
| 810 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 915 / 915 | same |
| 811 | step 11 | 11 / 11 |  | same |
| 812 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 995 / 995 | same |
| 813 | step 11 | 11 / 11 |  | same |
| 814 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1075 / 1075 | same |
| 815 | step 11 | 11 / 11 |  | same |
| 816 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1147 / 1147 | same |
| 817 | step 11 | 11 / 11 |  | same |
| 818 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1185 / 1185 | same |
| 819 | step 11 | 11 / 11 |  | same |
| 820 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1257 / 1257 | same |
| 821 | step 11 | 11 / 11 |  | same |
| 822 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1324 / 1324 | same |
| 823 | step 11 | 11 / 11 |  | same |
| 824 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1390 / 1390 | same |
| 825 | step 11 | 11 / 11 |  | same |
| 826 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1428 / 1428 | same |
| 827 | step 11 | 11 / 11 |  | same |
| 828 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1495 / 1495 | same |
| 829 | step 11 | 11 / 11 |  | same |
| 830 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1547 / 1547 | same |
| 831 | Harnessimp: pardon Brawlo killer | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1547 / 1547 | same |
| 834 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1572 / 1572 | same |
| 842 | Harnessimp: flag char Brawlo plr thief | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: rngseed 142030 | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: load mob 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: string char hassan name foe hassan | 1 (prompt) / 1 (prompt) |  | same |
| 847 | step 11 | 11 / 11 |  | same |
| 848 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 51 / 51 | same |
| 849 | step 11 | 11 / 11 |  | same |
| 850 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 91 / 91 | same |
| 851 | step 11 | 11 / 11 |  | same |
| 852 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 157 / 157 | same |
| 853 | step 11 | 11 / 11 |  | same |
| 854 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 234 / 234 | same |
| 855 | step 11 | 11 / 11 |  | same |
| 856 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 296 / 296 | same |
| 857 | step 11 | 11 / 11 |  | same |
| 858 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 331 / 331 | same |
| 859 | step 11 | 11 / 11 |  | same |
| 860 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 406 / 406 | same |
| 861 | step 11 | 11 / 11 |  | same |
| 862 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 474 / 474 | same |
| 863 | step 11 | 11 / 11 |  | same |
| 864 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 537 / 537 | same |
| 865 | step 11 | 11 / 11 |  | same |
| 866 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 575 / 575 | same |
| 867 | step 11 | 11 / 11 |  | same |
| 868 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 640 / 640 | same |
| 869 | step 11 | 11 / 11 |  | same |
| 870 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 692 / 692 | same |
| 871 | step 11 | 11 / 11 |  | same |
| 872 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 744 / 744 | same |
| 873 | step 11 | 11 / 11 |  | same |
| 874 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 786 / 786 | same |
| 875 | step 11 | 11 / 11 |  | same |
| 876 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 853 / 853 | same |
| 877 | step 11 | 11 / 11 |  | same |
| 878 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 924 / 924 | same |
| 879 | step 11 | 11 / 11 |  | same |
| 880 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 992 / 992 | same |
| 881 | step 11 | 11 / 11 |  | same |
| 882 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1029 / 1029 | same |
| 883 | step 11 | 11 / 11 |  | same |
| 884 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1088 / 1088 | same |
| 885 | step 11 | 11 / 11 |  | same |
| 886 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1153 / 1153 | same |
| 887 | step 11 | 11 / 11 |  | same |
| 888 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1211 / 1211 | same |
| 889 | step 11 | 11 / 11 |  | same |
| 890 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1248 / 1248 | same |
| 891 | step 11 | 11 / 11 |  | same |
| 892 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1329 / 1329 | same |
| 893 | step 11 | 11 / 11 |  | same |
| 894 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1394 / 1394 | same |
| 895 | step 11 | 11 / 11 |  | same |
| 896 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1463 / 1463 | same |
| 897 | Harnessimp: pardon Brawlo thief | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1499 / 1499 | same |
| 900 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1499 / 1499 | same |
| 908 | Harnessimp: set char Brawlo align -800 | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: rngseed 142031 | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: set char foe align 0 | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 917 | step 11 | 11 / 11 |  | same |
| 918 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 131 / 131 | same |
| 919 | step 11 | 11 / 11 |  | same |
| 920 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 157 / 157 | same |
| 921 | step 11 | 11 / 11 |  | same |
| 922 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 213 / 213 | same |
| 923 | step 11 | 11 / 11 |  | same |
| 924 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 274 / 274 | same |
| 925 | step 11 | 11 / 11 |  | same |
| 926 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 339 / 339 | same |
| 927 | step 11 | 11 / 11 |  | same |
| 928 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 369 / 369 | same |
| 929 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 401 / 401 | same |
| 932 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 401 / 401 | same |
| 940 | Harnessimp: set char Brawlo align 800 | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: rngseed 142032 | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: set char foe align -900 | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 949 | step 11 | 11 / 11 |  | same |
| 950 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 91 / 91 | same |
| 951 | step 11 | 11 / 11 |  | same |
| 952 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 168 / 168 | same |
| 953 | step 11 | 11 / 11 |  | same |
| 954 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 226 / 226 | same |
| 955 | step 11 | 11 / 11 |  | same |
| 956 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 277 / 277 | same |
| 957 | step 11 | 11 / 11 |  | same |
| 958 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 318 / 318 | same |
| 959 | step 11 | 11 / 11 |  | same |
| 960 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 398 / 398 | same |
| 961 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 398 / 398 | same |
| 964 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 426 / 426 | same |
| 972 | Harnessimp: set char Brawlo align 0 | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: advance Brawlo 35 | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: set char Brawlo hp 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: set char Brawlo gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: goto 3728 | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: rngseed 142033 | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 985 | step 11 | 11 / 11 |  | same |
| 986 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 987 | step 11 | 11 / 11 |  | same |
| 988 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 989 | step 11 | 11 / 11 |  | same |
| 990 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 146 / 146 | same |
| 991 | step 11 | 11 / 11 |  | same |
| 992 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 225 / 225 | same |
| 993 | step 11 | 11 / 11 |  | same |
| 994 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 250 / 250 | same |
| 995 | step 11 | 11 / 11 |  | same |
| 996 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 310 / 310 | same |
| 997 | step 11 | 11 / 11 |  | same |
| 998 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 358 / 358 | same |
| 999 | step 11 | 11 / 11 |  | same |
| 1000 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 401 / 401 | same |
| 1001 | step 11 | 11 / 11 |  | same |
| 1002 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 419 / 419 | same |
| 1003 | step 11 | 11 / 11 |  | same |
| 1004 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 466 / 466 | same |
| 1005 | step 11 | 11 / 11 |  | same |
| 1006 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 494 / 494 | same |
| 1007 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 494 / 494 | same |
| 1014 | Harnessimp: rngseed 142034 | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | step 11 | 11 / 11 |  | same |
| 1022 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 64 / 64 | same |
| 1023 | step 11 | 11 / 11 |  | same |
| 1024 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 88 / 88 | same |
| 1025 | step 11 | 11 / 11 |  | same |
| 1026 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 147 / 147 | same |
| 1027 | step 11 | 11 / 11 |  | same |
| 1028 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 198 / 198 | same |
| 1029 | step 11 | 11 / 11 |  | same |
| 1030 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 248 / 248 | same |
| 1031 | step 11 | 11 / 11 |  | same |
| 1032 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 270 / 270 | same |
| 1033 | step 11 | 11 / 11 |  | same |
| 1034 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 302 / 302 | same |
| 1035 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 302 / 302 | same |
| 1042 | Harnessimp: rngseed 142035 | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | step 11 | 11 / 11 |  | same |
| 1050 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 40 / 40 | same |
| 1051 | step 11 | 11 / 11 |  | same |
| 1052 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 58 / 58 | same |
| 1053 | step 11 | 11 / 11 |  | same |
| 1054 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 113 / 113 | same |
| 1055 | step 11 | 11 / 11 |  | same |
| 1056 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 148 / 148 | same |
| 1057 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 148 / 148 | same |
| 1064 | Harnessimp: rngseed 142036 | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | step 11 | 11 / 11 |  | same |
| 1069 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 38 / 38 | same |
| 1070 | step 11 | 11 / 11 |  | same |
| 1071 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 121 / 121 | same |
| 1072 | step 11 | 11 / 11 |  | same |
| 1073 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 172 / 172 | same |
| 1074 | step 11 | 11 / 11 |  | same |
| 1075 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 239 / 239 | same |
| 1076 | step 11 | 11 / 11 |  | same |
| 1077 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 288 / 288 | same |
| 1078 | step 11 | 11 / 11 |  | same |
| 1079 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 319 / 319 | same |
| 1080 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 347 / 347 | same |
| 1087 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Brawlo: score | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Brawlo`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Brawlo: stock WILL ECHO after 'Give me a password for Brawlo: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Brawlo: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo has entered the game.

<<20>>
```

</details>

#### Brawlo

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Brawlo (Y/N)? New character.
Give me a password for Brawlo:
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

### Step 7: `Brawlo: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Magpie`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Magpie: stock WILL ECHO after 'Give me a password for Magpie: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Magpie: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie has entered the game.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie has entered the game.

<<20>>
```

</details>

#### Magpie

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Magpie (Y/N)? New character.
Give me a password for Magpie:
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
dagger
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
Brawlo the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Magpie: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Magpie

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessimp: rngseed 142000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 11: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 12: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 13: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 14: `Harnessimp: advance Brawlo 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 15: `Harnessimp: set skill Brawlo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 16: `Harnessimp: set char Brawlo hp 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 17: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 18: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 31, port 31.
RNG trace: 52440 draws in 13986 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 19: `Harnessimp: set skill Harnessimp all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: set char Harnessimp mana 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 21: `Harnessimp: restore Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 22: `Harnessimp: transfer Magpie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Magpie arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie arrives from a puff of smoke.

<<5000>>
```

</details>

#### Magpie

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 23: `Harnessimp: advance Magpie 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Magpie

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<20>>
```

</details>

### Step 24: `Harnessimp: set skill Magpie all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 25: `Harnessimp: set char Magpie hp 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 26: `Harnessimp: set char Magpie mana 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 27: `Harnessimp: restore Magpie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 28: `Magpie: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Magpie goes to sleep.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie goes to sleep.

<<5000>>
```

</details>

#### Magpie

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<5000>>
```

</details>

### Step 29: `Harnessimp: rngseed 142001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 30: `Harnessimp: cast 'charm person' Magpie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Magpie now follows you.
Magpie looks at you with adoring eyes.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'charm person'.

<<5000>>
```

</details>

### Step 31: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 32: `Magpie: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Magpie wakes and stands up.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie wakes and stands up.

<<5000>>
```

</details>

#### Magpie

Same on both (10 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 33: `Harnessimp: stat char Magpie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Magpie
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 5000/5000  Move: 274/274  Practices: 34
Lv: 30  Class: mage  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by charm
Master: Harnessimp  Leader: Harnessimp  Pet: (none)
Short description:
Long  description: (none)
Spell: 'charm person' modifies none by 0 for 11 hours with bits charm, level 45.

<<20>>
```

</details>

### Step 34: `Harnessimp: rngseed 142002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 35: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<5000>>
```

</details>

### Step 36: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 38: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 39: `Harnessimp: order Magpie cast 'magic missile' foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Magpie utters the words, 'waouq wuggurz'.
Magpie's magic missile wounds the beggar.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Magpie utters the words, 'waouq wuggurz'.
Magpie's magic missile wounds the beggar.

<<5000>>
```

</details>

#### Magpie

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp orders you to 'cast 'magic missile' foe'.
Your magic missile wounds the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 40: `Harnessimp: wait_out`

Passes: stock 5 (prompt), port 5 (prompt) (ran 5).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie's pierce scratches the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie's pierce scratches the beggar.

<<5000>>
```

</details>

#### Magpie

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
Your pierce scratches the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 41: `Magpie: wait_out`

Passes: stock 8 (prompt), port 8 (prompt) (ran 8).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Magpie

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 42: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie's pierce scratches the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie's pierce scratches the beggar.

<<5000>>
```

</details>

#### Magpie

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
Your pierce scratches the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 43: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 75, port 75.
RNG trace: 218 draws in 195 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 44: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Magpie.
Magpie's pierce scratches the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Magpie.
Magpie's pierce scratches the beggar.

<<5000>>
```

</details>

#### Magpie

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar's trip misses you.
Your pierce scratches the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 45: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 91, port 91.
RNG trace: 35 draws in 32 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 46: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 47: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<5000>>
```

</details>

### Step 48: `Harnessimp: stat char Magpie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Magpie
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 4985/5000  Move: 274/274  Practices: 34
Lv: 30  Class: mage  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by charm
Master: Harnessimp  Leader: Harnessimp  Pet: (none)
Short description:
Long  description: (none)
Spell: 'charm person' modifies none by 0 for 11 hours with bits charm, level 45.

<<20>>
```

</details>

### Step 49: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 110, port 110.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 50: `Harnessimp: rngseed 142003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 51: `Harnessimp: order Magpie cast 'magic missile' Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Magpie

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp orders you to 'cast 'magic missile' Harnessimp'.
Join a clan if you want to kill players.
Not on that target.

<<5000>>
```

</details>

### Step 52: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 53: `Magpie: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Magpie

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 54: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18, port 18.
RNG trace: 18 draws in 18 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 55: `Harnessimp: nofollow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You no longer accept followers.
Magpie stops following you.

<<20>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

You stop following Harnessimp.

<<5000>>
```

</details>

### Step 56: `Harnessimp: nofollow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You now accept followers.

<<20>>
```

</details>

### Step 57: `Harnessimp: stat char Magpie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Magpie
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 4985/5000  Move: 274/274  Practices: 34
Lv: 30  Class: mage  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 58: `Harnessimp: rngseed 142004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 59: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<5000>>
```

</details>

### Step 60: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 61: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 62: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 63: `Harnessimp: force foe sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar goes to sleep.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<5000>>
```

</details>

### Step 64: `Harnessimp: rngseed 142005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 65: `Harnessimp: cast 'charm person' foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'charm person'.

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'qpabraw dudasabru'.

<<5000>>
```

</details>

### Step 66: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 67: `Harnessimp: rngseed 142006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 68: `Harnessimp: cast 'charm person' foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar now follows you.
The beggar looks at you with adoring eyes.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'charm person'.

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'qpabraw dudasabru'.

<<5000>>
```

</details>

### Step 69: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 70: `Harnessimp: switch foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<6000>>
```

</details>

### Step 71: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<6000>>
```

</details>

### Step 72: `Harnessimp: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Limbo [Room 2]
Magpie the Maker of Staves is here.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<6000>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wakes and stands up.

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wakes and stands up.

<<5000>>
```

</details>

### Step 73: `Harnessimp: cast 'magic missile' Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that on your own follower.

<<6000>>
```

</details>

### Step 74: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<6000>>
```

</details>

### Step 75: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 76: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 77: `Harnessimp: nofollow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You no longer accept followers.
The beggar stops following you.

<<20>>
```

</details>

### Step 78: `Harnessimp: nofollow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You now accept followers.

<<20>>
```

</details>

### Step 79: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<5000>>
```

</details>

#### Magpie

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<5000>>
```

</details>

### Step 80: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 41, port 41.
RNG trace: 64 draws in 61 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 81: `Magpie: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Magpie has left the game.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Magpie has left the game.

<<5000>>
```

</details>

#### Magpie

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 82: `Harnessimp: rngseed 142007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 83: `Harnessimp: load mob 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created someone!

<<5000>>
```

</details>

### Step 84: `Harnessimp: string char sorcerer name foe sorcerer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 85: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 86: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 87: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sorcerer fades into existence.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer fades into existence.
You parry the sorcerer's attack.
The sorcerer is in excellent condition.

<<5000>>
```

</details>

### Step 88: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The sorcerer's magic MUTILATES Brawlo!
The sorcerer tries to disarm Brawlo, but fails.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sorcerer's attack.
The sorcerer's magic MUTILATES you!
The sorcerer tries to disarm you, but fails.
The sorcerer parries your attack.
The sorcerer is in excellent condition.

<<4961>>
```

</details>

### Step 89: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 92, port 92.
RNG trace: 92 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 90: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic maims Brawlo!
Brawlo's slash misses the sorcerer.
Brawlo's slash misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sorcerer's magic maims you!
Your slash misses the sorcerer.
Your slash misses the sorcerer.
The sorcerer is in excellent condition.

<<4926>>
```

</details>

### Step 91: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 135, port 135.
RNG trace: 43 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 92: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The sorcerer's fireball === OBLITERATES === Brawlo!
The sorcerer's magic maims Brawlo!
The sorcerer's magic MUTILATES Brawlo!
The sorcerer's magic MUTILATES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The sorcerer's fireball === OBLITERATES === you!
The sorcerer's magic maims you!
The sorcerer's magic MUTILATES you!
The sorcerer's magic MUTILATES you!
The sorcerer dodges your attack.
The sorcerer parries your attack.
The sorcerer is in excellent condition.

<<4731>>
```

</details>

### Step 93: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 224, port 224.
RNG trace: 89 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 94: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 95: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 224, port 224.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 96: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A sorcerer is guarding the entrance.
Harnessimp the Swordpupil is here.

<<4731>>
```

</details>

### Step 97: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 98: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 99: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 101: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the sorcerer.

<<5000>>
```

</details>

### Step 102: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 103: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 224, port 224.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 104: `Harnessimp: rngseed 142008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 105: `Harnessimp: load mob 2203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created someone!

<<5000>>
```

</details>

### Step 106: `Harnessimp: string char mage name foe mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 107: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 108: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 109: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A powerful mage fades into existence.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A powerful mage fades into existence.
You parry a powerful mage's attack.
A powerful mage is in excellent condition.

<<5000>>
```

</details>

### Step 110: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

A powerful mage's pound hits Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A powerful mage's pound hits you.
A powerful mage dodges your attack.
A powerful mage is in excellent condition.

<<4988>>
```

</details>

### Step 111: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 104, port 104.
RNG trace: 104 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 112: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A powerful mage's pound wounds Brawlo.
Brawlo's slash misses a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A powerful mage's pound wounds you.
A powerful mage parries your attack.
Your slash misses a powerful mage.
A powerful mage is in excellent condition.

<<4971>>
```

</details>

### Step 113: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 147, port 147.
RNG trace: 43 draws in 39 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 114: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash misses a powerful mage.
A powerful mage parries your attack.
A powerful mage is in excellent condition.

<<4971>>
```

</details>

### Step 115: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 186, port 186.
RNG trace: 39 draws in 36 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 116: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

A powerful mage's pound hits Brawlo.
Brawlo's slash scratches a powerful mage.

<<20>>
Brawlo turns blue and shivers.
A powerful mage's chilling touch injures Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

A powerful mage's pound hits you.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4962>>
A powerful mage's chilling touch injures you.
A powerful mage has a few scratches.

<<4947>>
```

</details>

### Step 117: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 235, port 235.
RNG trace: 49 draws in 39 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 118: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 119: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 235, port 235.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 120: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
(White Aura) A man is here, studying some books.
Harnessimp the Swordpupil is here.

<<4947>>
```

</details>

### Step 121: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 122: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 123: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 124: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 125: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 126: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -1 for 6 hours with bits none, level 22.

<<20>>
```

</details>

### Step 127: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 235, port 235.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 128: `Harnessimp: rngseed 142009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 129: `Harnessimp: load mob 7201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the senior mindflayer!

<<5000>>
```

</details>

### Step 130: `Harnessimp: string char senior name foe senior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
The senior mindflayer is in excellent condition.

<<5000>>
```

</details>

### Step 131: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 132: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 133: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 134: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash hits the senior mindflayer.
The senior mindflayer dodges your attack.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 135: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 73, port 73.
RNG trace: 73 draws in 55 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 136: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The senior mindflayer's pierce grazes Brawlo.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The senior mindflayer's pierce grazes you.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<4995>>
```

</details>

### Step 137: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 112, port 112.
RNG trace: 39 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 138: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<4995>>
```

</details>

### Step 139: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 151, port 151.
RNG trace: 39 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 140: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the senior mindflayer.
Brawlo's slash misses the senior mindflayer.

<<20>>
Brawlo looks tired and weak.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You block the senior mindflayer's attack with your shield.
Your slash grazes the senior mindflayer.
Your slash misses the senior mindflayer.
The senior mindflayer has a few scratches.

<<4995>>
You feel your strength slip away.
The senior mindflayer has a few scratches.

<<4995>>
```

</details>

### Step 141: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.
RNG trace: 45 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 142: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 143: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 144: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
The senior mindflayer walks around here, looking for something useful.
Harnessimp the Swordpupil is here.

<<4995>>
```

</details>

### Step 145: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 146: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 147: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 148: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 149: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 150: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 4 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 6 hours with bits none, level 22.

<<20>>
```

</details>

### Step 151: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 152: `Harnessimp: rngseed 142010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Harnessimp: load mob 9202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
The cyclops's kick wounds Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cyclops!
You parry the cyclops's attack.
The cyclops's kick wounds you.
The cyclops is in excellent condition.

<<4983>>
```

</details>

### Step 154: `Harnessimp: string char cyclops name foe cyclops`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 155: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
The cyclops dodges your attack.
The cyclops is in awful condition.

<<4983>>
```

</details>

### Step 156: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 157: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 158: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The cyclops gets a wild look in his eyes.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
The cyclops gets a wild look in his eyes.
The cyclops dodges your attack.
The cyclops is in excellent condition.

<<4983>>
```

</details>

### Step 159: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 114, port 114.
RNG trace: 114 draws in 61 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 160: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims Brawlo!
The cyclops's smash maims Brawlo!
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims you!
The cyclops's smash maims you!
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4911>>
```

</details>

### Step 161: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 164, port 164.
RNG trace: 50 draws in 40 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 162: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo appears to be blinded.

<<20>>
The cyclops's smash maims Brawlo!
Brawlo's slash misses the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You are blinded!

<<4911>>
Someone's smash maims you!
Your slash misses someone.

<<4876>>
```

</details>

### Step 163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 207, port 207.
RNG trace: 43 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 164: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 165: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 207, port 207.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 166: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Someone has transferred you.
You can't see a thing!

<<4876>>
```

</details>

### Step 167: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 168: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 169: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 170: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 171: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 172: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 4 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 6 hours with bits none, level 22.

<<20>>
```

</details>

### Step 173: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 207, port 207.
RNG trace: 17 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 174: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: weaken
Spell: chill touch

<<5000>>
```

</details>

### Step 175: `Harnessimp: rngseed 142011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 176: `Harnessimp: load mob 3405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the priest!

<<5000>>
```

</details>

### Step 177: `Harnessimp: string char priest name foe priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 178: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 179: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 180: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You block the priest's attack with your shield.
The priest is in excellent condition.

<<5000>>
```

</details>

### Step 181: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
The priest parries your attack.
Your slash scratches the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 182: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.
RNG trace: 96 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 183: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The priest's pound grazes Brawlo.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The priest's pound grazes you.
Your slash scratches the priest.
The priest has a few scratches.

<<4992>>
```

</details>

### Step 184: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 116, port 116.
RNG trace: 20 draws in 16 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 185: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
The priest has a few scratches.

<<4992>>
```

</details>

### Step 186: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 150, port 150.
RNG trace: 34 draws in 33 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 187: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The priest's harm spell *** DEVASTATES *** Brawlo!
Brawlo's slash misses the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The priest's harm spell *** DEVASTATES *** you!
You parry the priest's attack.
Your slash misses the priest.
The priest has a few scratches.

<<4928>>
```

</details>

### Step 188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 223, port 223.
RNG trace: 73 draws in 66 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 189: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 223, port 223.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 191: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
(White Aura) A priest of God stands here solemnly speaking words of praise.
Harnessimp the Swordpupil is here.

<<4928>>
```

</details>

### Step 192: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 193: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 194: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 196: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 197: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 3 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 5 hours with bits none, level 22.

<<20>>
```

</details>

### Step 198: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 248, port 248.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 199: `Harnessimp: rngseed 142012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 200: `Harnessimp: load mob 7042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the guardian naga!

<<5000>>
```

</details>

### Step 201: `Harnessimp: string char naga name foe naga`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 202: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 203: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 204: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
The guardian naga is in excellent condition.

<<5000>>
```

</details>

### Step 205: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian naga's kick misses Brawlo.
Brawlo's slash hits the guardian naga.
Brawlo's slash misses the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
The guardian naga's kick misses you.
Your slash hits the guardian naga.
Your slash misses the guardian naga.
The guardian naga has a few scratches.

<<5000>>
```

</details>

### Step 206: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 85, port 85.
RNG trace: 85 draws in 54 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 207: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian naga's kick hits Brawlo.
Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
The guardian naga's kick hits you.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4990>>
```

</details>

### Step 208: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 106, port 106.
RNG trace: 21 draws in 16 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 209: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash misses the guardian naga.
The guardian naga parries your attack.
The guardian naga has a few scratches.

<<4990>>
```

</details>

### Step 210: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 150, port 150.
RNG trace: 44 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 211: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the guardian naga.
Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash hits the guardian naga.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4990>>
```

</details>

### Step 212: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 205, port 205.
RNG trace: 55 draws in 46 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 213: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian naga's slash hits Brawlo.
The guardian naga tries to disarm Brawlo, but fails.
Brawlo's slash misses the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian naga's slash hits you.
The guardian naga tries to disarm you, but fails.
Your slash misses the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 214: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 250, port 250.
RNG trace: 45 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 215: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian naga's slash misses Brawlo.
Brawlo's slash misses the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian naga's slash misses you.
Your slash misses the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 216: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 268, port 268.
RNG trace: 18 draws in 14 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 217: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian naga's spell wounds Brawlo.
Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian naga's spell wounds you.
You block the guardian naga's attack with your shield.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4963>>
```

</details>

### Step 218: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 319, port 319.
RNG trace: 51 draws in 46 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 219: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 220: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 319, port 319.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 221: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
The guardian naga looks kindly at you.
Harnessimp the Swordpupil is here.

<<4963>>
```

</details>

### Step 222: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 223: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 224: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 225: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 226: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 227: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 3 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 5 hours with bits none, level 22.

<<20>>
```

</details>

### Step 228: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 342, port 342.
RNG trace: 23 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 229: `Harnessimp: rngseed 142013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 230: `Harnessimp: load mob 3404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
The guardian vampire tries to disarm Brawlo, but fails.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has created The guardian vampire!
You parry The guardian vampire's attack.
The guardian vampire tries to disarm you, but fails.
The guardian vampire is in excellent condition.

<<5000>>
```

</details>

### Step 231: `Harnessimp: string char vampire name foe vampire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry The guardian vampire's attack.
The guardian vampire dodges your attack.
The guardian vampire is in excellent condition.

<<5000>>
```

</details>

### Step 232: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 233: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 234: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 235: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash mauls Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash mauls you.
The guardian vampire dodges your attack.
The guardian vampire dodges your attack.
The guardian vampire is in excellent condition.

<<4979>>
```

</details>

### Step 236: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 125, port 125.
RNG trace: 125 draws in 76 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 237: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash mauls Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash mauls you.
The guardian vampire parries your attack.
The guardian vampire is in excellent condition.

<<4957>>
```

</details>

### Step 238: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 171, port 171.
RNG trace: 46 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 239: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash wounds Brawlo.
Brawlo's slash misses The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash wounds you.
The guardian vampire dodges your attack.
Your slash misses The guardian vampire.
The guardian vampire is in excellent condition.

<<4937>>
```

</details>

### Step 240: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 202, port 202.
RNG trace: 31 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 241: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash mauls Brawlo.
Brawlo's slash misses The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's slash mauls you.
Your slash misses The guardian vampire.
The guardian vampire is in excellent condition.

<<4915>>
```

</details>

### Step 242: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 250, port 250.
RNG trace: 48 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 243: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo screams in agony as plague sores erupt from his skin.

<<20>>
The guardian vampire's slash decimates Brawlo!
Brawlo's slash misses The guardian vampire.
Brawlo's slash misses The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You scream in agony as plague sores erupt from your skin.
The guardian vampire is in excellent condition.

<<4915>>
The guardian vampire's slash decimates you!
Your slash misses The guardian vampire.
Your slash misses The guardian vampire.
The guardian vampire is in excellent condition.

<<4889>>
```

</details>

### Step 244: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 301, port 301.
RNG trace: 51 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 245: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 246: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 301, port 301.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 247: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A vampire is here hiding his face from your light source.
Harnessimp the Swordpupil is here.

<<4889>>
```

</details>

### Step 248: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 249: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 250: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 252: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 253: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 3 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 5 hours with bits none, level 22.

<<20>>
```

</details>

### Step 254: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 330, port 330.
RNG trace: 29 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 255: `Harnessimp: rngseed 142014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 256: `Harnessimp: load mob 2014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ok.
The evil necromancer's pound hits Brawlo.
The evil necromancer trips Brawlo, sending him to the ground.
The evil necromancer's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has created the evil necromancer!
The evil necromancer's pound hits you.
The evil necromancer trips you and you go down!
The evil necromancer's trip scratches you.
The evil necromancer is in excellent condition.

<<4988>>
```

</details>

### Step 257: `Harnessimp: string char necromancer name foe necromancer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 258: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 260: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 261: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the evil necromancer's attack with your shield.
The evil necromancer dodges your attack.
The evil necromancer is in excellent condition.

<<4988>>
```

</details>

### Step 262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 76, port 76.
RNG trace: 76 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 263: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The evil necromancer tries to disarm Brawlo, but fails.
Brawlo's slash scratches the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the evil necromancer's attack with your shield.
The evil necromancer tries to disarm you, but fails.
Your slash scratches the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4988>>
```

</details>

### Step 264: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 106, port 106.
RNG trace: 30 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 265: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The evil necromancer's pound hits Brawlo.
Brawlo's slash misses the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The evil necromancer's pound hits you.
Your slash misses the evil necromancer.
The evil necromancer dodges your attack.
The evil necromancer has a few scratches.

<<4979>>
```

</details>

### Step 266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 154, port 154.
RNG trace: 48 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 267: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The evil necromancer's pound hits Brawlo.
The evil necromancer tries to disarm Brawlo, but fails.
Brawlo's slash grazes the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You feel unclean.
The evil necromancer's pound hits you.
The evil necromancer tries to disarm you, but fails.
Your slash grazes the evil necromancer.
The evil necromancer has a few scratches.

<<4973>>
```

</details>

### Step 268: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 217, port 217.
RNG trace: 63 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 269: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 270: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 217, port 217.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 271: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
The evil necromancer makes undead soldiers from corpses.
Harnessimp the Swordpupil is here.

<<4973>>
```

</details>

### Step 272: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 273: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 274: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 275: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 276: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 277: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 2 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 4 hours with bits none, level 22.

<<20>>
```

</details>

### Step 278: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 241, port 241.
RNG trace: 24 draws in 24 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 279: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: weaken
Spell: chill touch

<<5000>>
```

</details>

### Step 280: `Harnessimp: rngseed 142015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 281: `Harnessimp: load mob 7041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the sea hag!

<<5000>>
```

</details>

### Step 282: `Harnessimp: string char hag name foe hag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 283: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 284: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 285: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ok.
The sea hag's slash grazes Brawlo.
The sea hag tries to disarm Brawlo, but fails.
Brawlo's slash scratches the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag's slash grazes you.
The sea hag tries to disarm you, but fails.
Your slash scratches the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4995>>
```

</details>

### Step 286: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 287: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 89, port 89.
RNG trace: 110 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash misses the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash misses the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4995>>
```

</details>

### Step 288: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 289: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 110, port 110.
RNG trace: 44 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash scratches Brawlo.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash scratches you.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4991>>
```

</details>

### Step 290: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 291: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 154, port 154.
RNG trace: 19 draws in 18 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag dodges your attack.
The sea hag dodges your attack.
The sea hag has a few scratches.

<<4991>>
```

</details>

### Step 292: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 293: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 199, port 199.
RNG trace: 54 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash grazes Brawlo.
Brawlo's slash misses the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sea hag's slash grazes you.
Your slash misses the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4983>>
```

</details>

### Step 294: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 295: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 250, port 250.
RNG trace: 48 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag tries to disarm Brawlo, but fails.
Brawlo's slash scratches the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag tries to disarm you, but fails.
Your slash scratches the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4983>>
```

</details>

### Step 296: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 297: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 275, port 275.
RNG trace: 42 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash scratches Brawlo.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash scratches you.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4979>>
```

</details>

### Step 298: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 299: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 317, port 317.
RNG trace: 25 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash scratches Brawlo.
The sea hag trips Brawlo, sending him to the ground.
The sea hag's trip grazes Brawlo.
Brawlo's slash hits the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The sea hag's slash scratches you.
The sea hag trips you and you go down!
The sea hag's trip grazes you.
Your slash hits the sea hag.
The sea hag has a few scratches.

<<4969>>
```

</details>

### Step 300: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 301: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 365, port 365.
RNG trace: 45 draws in 40 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4969>>
```

</details>

### Step 302: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 303: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 413, port 413.
RNG trace: 52 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash hits the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag dodges your attack.
Your slash hits the sea hag.
The sea hag has a few scratches.

<<4969>>
```

</details>

### Step 304: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 305: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 439, port 439.
RNG trace: 42 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash misses Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash misses you.
The sea hag dodges your attack.
The sea hag has a few scratches.

<<4969>>
```

</details>

### Step 306: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 307: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 481, port 481.
RNG trace: 16 draws in 13 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4969>>
```

</details>

### Step 308: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 309: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 521, port 521.
RNG trace: 49 draws in 39 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4969>>
```

</details>

### Step 310: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 311: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 573, port 573.
RNG trace: 50 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash hits Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash hits you.
The sea hag dodges your attack.
The sea hag has a few scratches.

<<4957>>
```

</details>

### Step 312: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 313: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 596, port 596.
RNG trace: 37 draws in 36 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4957>>
```

</details>

### Step 314: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 315: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 633, port 633.
RNG trace: 24 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag trips Brawlo, sending him to the ground.
The sea hag's trip scratches Brawlo.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag trips you and you go down!
The sea hag's trip scratches you.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4953>>
```

</details>

### Step 316: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 317: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 684, port 684.
RNG trace: 51 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the sea hag's attack with your shield.
Your slash grazes the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4953>>
```

</details>

### Step 318: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 319: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 733, port 733.
RNG trace: 53 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash grazes Brawlo.
The sea hag trips Brawlo, sending him to the ground.
The sea hag's trip grazes Brawlo.
Brawlo's slash scratches the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The sea hag's slash grazes you.
The sea hag trips you and you go down!
The sea hag's trip grazes you.
Your slash scratches the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4940>>
```

</details>

### Step 320: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 321: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 761, port 761.
RNG trace: 67 draws in 60 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4943>>
```

</details>

### Step 322: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 323: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 828, port 828.
RNG trace: 20 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash injures Brawlo.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash injures you.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4929>>
```

</details>

### Step 324: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 325: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 874, port 874.
RNG trace: 45 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag trips Brawlo, sending him to the ground.
The sea hag's trip grazes Brawlo.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag trips you and you go down!
The sea hag's trip grazes you.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4924>>
```

</details>

### Step 326: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 327: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 925, port 925.
RNG trace: 49 draws in 45 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4924>>
```

</details>

### Step 328: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 329: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 942, port 942.
RNG trace: 50 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash injures Brawlo.
Brawlo's slash hits the sea hag.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sea hag's slash injures you.
Your slash hits the sea hag.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4910>>
```

</details>

### Step 330: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 331: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 992, port 992.
RNG trace: 22 draws in 19 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash injures Brawlo.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sea hag's slash injures you.
Your slash misses the sea hag.
The sea hag dodges your attack.
The sea hag has a few scratches.

<<4896>>
```

</details>

### Step 332: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 333: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1042, port 1042.
RNG trace: 52 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag trips Brawlo, sending him to the ground.
The sea hag's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the sea hag's attack with your shield.
The sea hag trips you and you go down!
The sea hag's trip scratches you.
The sea hag dodges your attack.
The sea hag has a few scratches.

<<4892>>
```

</details>

### Step 334: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 335: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1094, port 1094.
RNG trace: 45 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash grazes Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash grazes you.
The sea hag dodges your attack.
The sea hag has a few scratches.

<<4887>>
```

</details>

### Step 336: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 337: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1111, port 1111.
RNG trace: 46 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4887>>
```

</details>

### Step 338: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 339: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1157, port 1157.
RNG trace: 24 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash grazes Brawlo.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sea hag's slash grazes you.
The sea hag dodges your attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4879>>
```

</details>

### Step 340: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 341: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1208, port 1208.
RNG trace: 47 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash grazes Brawlo.
The sea hag's trip misses Brawlo.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sea hag's slash grazes you.
The sea hag's trip misses you.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4872>>
```

</details>

### Step 342: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 343: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1256, port 1256.
RNG trace: 44 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4872>>
```

</details>

### Step 344: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 345: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1272, port 1272.
RNG trace: 52 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo turns slightly green, but it passes.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You feel momentarily ill, but it passes.
You parry the sea hag's attack.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4872>>
```

</details>

### Step 346: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 347: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1324, port 1324.
RNG trace: 21 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash hits the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag parries your attack.
Your slash hits the sea hag.
The sea hag has a few scratches.

<<4872>>
```

</details>

### Step 348: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 349: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1369, port 1369.
RNG trace: 45 draws in 40 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4872>>
```

</details>

### Step 350: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 351: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1415, port 1415.
RNG trace: 48 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash injures Brawlo.
The sea hag trips Brawlo, sending him to the ground.
The sea hag's trip grazes Brawlo.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The sea hag's slash injures you.
The sea hag trips you and you go down!
The sea hag's trip grazes you.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4852>>
```

</details>

### Step 352: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 353: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1438, port 1438.
RNG trace: 44 draws in 40 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash grazes Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash grazes you.
The sea hag dodges your attack.
The sea hag has a few scratches.

<<4844>>
```

</details>

### Step 354: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 355: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1482, port 1482.
RNG trace: 21 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the sea hag's attack with your shield.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4844>>
```

</details>

### Step 356: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 357: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1529, port 1529.
RNG trace: 47 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash hits Brawlo.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash hits you.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4835>>
```

</details>

### Step 358: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1577, port 1577.
RNG trace: 46 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The sea hag's slash injures Brawlo.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash injures you.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4821>>
```

</details>

### Step 360: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1596, port 1596.
RNG trace: 63 draws in 54 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash misses the sea hag.
Brawlo's slash misses the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You feel unclean.
You parry the sea hag's attack.
Your slash misses the sea hag.
Your slash misses the sea hag.
The sea hag has a few scratches.

<<4824>>
```

</details>

### Step 362: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 363: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1659, port 1659.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 364: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
The sea hag is swimming around here.
Harnessimp the Swordpupil is here.

<<4824>>
```

</details>

### Step 365: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 366: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 367: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 369: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 370: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 0 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 2 hours with bits none, level 22.

<<20>>
```

</details>

### Step 371: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1659, port 1659.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 372: `Harnessimp: rngseed 142016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 373: `Harnessimp: load mob 8006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a rookie judge!

<<5000>>
```

</details>

### Step 374: `Harnessimp: string char judge name foe judge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 375: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 376: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 377: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
A rookie judge's high explosive ammo MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
A rookie judge's high explosive ammo MANGLES you!
A rookie judge is in excellent condition.

<<4944>>
```

</details>

### Step 378: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

A rookie judge trips Brawlo, sending him to the ground.
A rookie judge's trip grazes Brawlo.
Brawlo's slash misses a rookie judge.
Brawlo's slash misses a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
A rookie judge trips you and you go down!
A rookie judge's trip grazes you.
Your slash misses a rookie judge.
Your slash misses a rookie judge.
A rookie judge is in excellent condition.

<<4939>>
```

</details>

### Step 379: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 89, port 89.
RNG trace: 89 draws in 57 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 380: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 381: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 89, port 89.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 382: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A Rookie judge is on his first beat here.
Harnessimp the Swordpupil is here.

<<4939>>
```

</details>

### Step 383: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 384: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 385: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 386: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 387: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 388: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by none
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'weaken' modifies strength by -1 for 0 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 2 hours with bits none, level 22.

<<20>>
```

</details>

### Step 389: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 114, port 114.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 390: `Harnessimp: rngseed 142017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 391: `Harnessimp: load mob 7040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
The red dragon's slash decimates Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has created the red dragon!
The red dragon's slash decimates you!
The red dragon is in excellent condition.

<<4973>>
```

</details>

### Step 392: `Harnessimp: string char dragon name foe dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 393: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 394: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 395: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 396: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon's slash devastates Brawlo!
Brawlo's slash misses the red dragon.
Brawlo's slash misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's slash devastates you!
Your slash misses the red dragon.
Your slash misses the red dragon.
The red dragon is in excellent condition.

<<4944>>
```

</details>

### Step 397: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 120, port 120.
RNG trace: 120 draws in 61 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 398: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The red dragon's slash mauls Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon's slash mauls you.
The red dragon dodges your attack.
The red dragon is in excellent condition.

<<4921>>
```

</details>

### Step 399: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 172, port 172.
RNG trace: 52 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 400: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The red dragon's slash devastates Brawlo!
The red dragon disarms Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's slash devastates you!
The red dragon DISARMS you and sends your weapon flying!
The red dragon dodges your attack.
The red dragon is in excellent condition.

<<4892>>
```

</details>

### Step 401: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 192, port 192.
RNG trace: 49 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 402: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The red dragon's slash decimates Brawlo!
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon's slash decimates you!
You miss the red dragon.
The red dragon is in excellent condition.

<<4865>>
```

</details>

### Step 403: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 241, port 241.
RNG trace: 20 draws in 11 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 404: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The red dragon's slash decimates Brawlo!
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon's slash decimates you!
You miss the red dragon.
The red dragon is in excellent condition.

<<4837>>
```

</details>

### Step 405: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 290, port 290.
RNG trace: 49 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 406: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

The red dragon's slash decimates Brawlo!
Brawlo grazes the red dragon.

<<20>>
The red dragon breathes forth a cone of fire.
Brawlo is blinded by smoke!
The red dragon's blast of flame does UNSPEAKABLE things to Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

The red dragon's slash decimates you!
You graze the red dragon.
The red dragon has a few scratches.

<<4810>>
The red dragon breathes a cone of hot fire over you!
Your eyes tear up from smoke...you can't see a thing!
Someone's blast of flame does UNSPEAKABLE things to you!

<<4489>>
```

</details>

### Step 407: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 418, port 418.
RNG trace: 128 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 408: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 409: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 418, port 418.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 410: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Someone has transferred you.
You can't see a thing!

<<4489>>
```

</details>

### Step 411: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone has restored you.

<<5000>>
```

</details>

### Step 412: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 413: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 414: `Brawlo: get sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no sword here.

<<5000>>
```

</details>

### Step 415: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<5000>>
```

</details>

### Step 416: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone purges the room!

<<5000>>
```

</details>

### Step 417: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 418: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: -4  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 43  Full: 38  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by blind
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'fire breath' modifies hit roll by -4 for 0 hours with bits blind, level 32.
Spell: 'weaken' modifies strength by -1 for 0 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 2 hours with bits none, level 22.

<<20>>
```

</details>

### Step 419: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 418, port 418.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 420: `Harnessimp: rngseed 142018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 421: `Harnessimp: load mob 4150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ok.
The blue bat's shocking bite misses Brawlo.
The blue bat's shocking bite grazes Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone has created someone!
Someone's shocking bite misses you.
Someone's shocking bite grazes you.

<<4992>>
```

</details>

### Step 422: `Harnessimp: string char blue name foe blue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 423: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The blue bat's shocking bite grazes Brawlo.
The blue bat's shocking bite grazes Brawlo.
Brawlo misses the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's shocking bite grazes you.
Someone's shocking bite grazes you.
You miss someone.

<<4976>>
```

</details>

### Step 424: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 425: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 426: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
Brawlo misses the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
You block someone's attack with your shield.
You miss someone.

<<4973>>
```

</details>

### Step 427: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 94, port 94.
RNG trace: 94 draws in 79 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 428: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
The blue bat's shocking bite scratches Brawlo.
Brawlo misses the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
Someone's shocking bite scratches you.
You miss someone.

<<4967>>
```

</details>

### Step 429: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 115, port 115.
RNG trace: 21 draws in 18 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 430: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite hits Brawlo.
Brawlo misses the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block someone's attack with your shield.
Someone's shocking bite hits you.
You miss someone.

<<4958>>
```

</details>

### Step 431: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 168, port 168.
RNG trace: 53 draws in 45 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 432: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The blue bat breathes a bolt of lightning at Brawlo.
The blue bat's blast of lightning <<< ERADICATES >>> Brawlo!

<<20>>
The blue bat's shocking bite scratches Brawlo.
Brawlo misses the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Someone breathes a bolt of lightning at you!
Someone's blast of lightning <<< ERADICATES >>> you!

<<4823>>
Someone's shocking bite scratches you.
You block someone's attack with your shield.
You miss someone.

<<4822>>
```

</details>

### Step 433: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 241, port 241.
RNG trace: 73 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 434: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 435: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 241, port 241.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 436: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Someone has transferred you.
You can't see a thing!

<<4822>>
```

</details>

### Step 437: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone has restored you.

<<5000>>
```

</details>

### Step 438: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 439: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 440: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone purges the room!

<<5000>>
```

</details>

### Step 441: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 442: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: -4  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 43  Full: 38  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by blind
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'fire breath' modifies hit roll by -4 for 0 hours with bits blind, level 32.
Spell: 'weaken' modifies strength by -1 for 0 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 2 hours with bits none, level 22.

<<20>>
```

</details>

### Step 443: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 241, port 241.
RNG trace: 24 draws in 24 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 444: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: fire breath
Spell: weaken
Spell: chill touch

<<5000>>
```

</details>

### Step 445: `Harnessimp: rngseed 142019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 446: `Harnessimp: load mob 4152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ok.
The green bat's bite misses Brawlo.
The green bat's bite scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone has created someone!
Someone's bite misses you.
Someone's bite scratches you.

<<4999>>
```

</details>

### Step 447: `Harnessimp: string char green name foe green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 448: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 449: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 450: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 451: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo misses the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
Brawlo looks very ill.
The green bat's blast of gas <<< ERADICATES >>> Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You block someone's attack with your shield.
You block someone's attack with your shield.
You miss someone.

<<4999>>
Someone breathes out a cloud of poisonous gas!
You feel poison coursing through your veins.
Someone's blast of gas <<< ERADICATES >>> you!

<<4849>>
```

</details>

### Step 452: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.
RNG trace: 87 draws in 68 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 453: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 454: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 455: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Someone has transferred you.
You can't see a thing!

<<4849>>
```

</details>

### Step 456: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone has restored you.

<<5000>>
```

</details>

### Step 457: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 458: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 459: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone purges the room!

<<5000>>
```

</details>

### Step 460: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 461: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: -4  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 43  Full: 38  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by blind
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'fire breath' modifies hit roll by -4 for 0 hours with bits blind, level 32.
Spell: 'weaken' modifies strength by -1 for 0 hours with bits none, level 8.
Spell: 'chill touch' modifies strength by -1 for 2 hours with bits none, level 22.

<<20>>
```

</details>

### Step 462: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 463: `Harnessimp: rngseed 142020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 464: `Harnessimp: load mob 4153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone has created someone!

<<5000>>
```

</details>

### Step 465: `Harnessimp: string char white name foe white`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 466: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 467: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 468: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The white bat's freezing bite scratches Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You block someone's attack with your shield.
Someone's freezing bite scratches you.

<<4999>>
```

</details>

### Step 469: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite grazes Brawlo.
Brawlo misses the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's freezing bite grazes you.
You dodge someone's attack.
You miss someone.

<<4991>>
```

</details>

### Step 470: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 73, port 73.
RNG trace: 73 draws in 58 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 471: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite misses Brawlo.
Brawlo misses the white bat.
Brawlo misses the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

You block someone's attack with your shield.
Someone's freezing bite misses you.
You miss someone.
You miss someone.
The smoke leaves your eyes.
You feel stronger.
The white bat is in excellent condition.

<<4996>>
```

</details>

### Step 472: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 135, port 135.
RNG trace: 62 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 473: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite scratches Brawlo.
Brawlo grazes the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite scratches you.
You block the white bat's attack with your shield.
You graze the white bat.
The white bat has a few scratches.

<<4993>>
```

</details>

### Step 474: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 183, port 183.
RNG trace: 48 draws in 45 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 475: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite misses Brawlo.
Brawlo misses the white bat.

<<20>>
The white bat breathes out a freezing cone of frost!
The white bat's blast of frost <<< ERADICATES >>> Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

You block the white bat's attack with your shield.
The white bat's freezing bite misses you.
You miss the white bat.
The white bat has a few scratches.

<<4993>>
The white bat breathes a freezing cone of frost over you!
The white bat's blast of frost <<< ERADICATES >>> you!
The white bat has a few scratches.

<<4866>>
```

</details>

### Step 476: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 255, port 255.
RNG trace: 72 draws in 57 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 477: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 478: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 255, port 255.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 479: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A white bat rests on the ceiling.  You wonder where the cold is coming from.
Harnessimp the Swordpupil is here.

<<4866>>
```

</details>

### Step 480: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 481: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 482: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 483: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 484: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 485: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 48  Full: 36  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -1 for 1 hours with bits none, level 22.

<<20>>
```

</details>

### Step 486: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 255, port 255.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 487: `Harnessimp: rngseed 142021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 488: `Harnessimp: load mob 4154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the black bat!

<<5000>>
```

</details>

### Step 489: `Harnessimp: string char black name foe black`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 490: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 491: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
The black bat's acidic bite scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the black bat's attack with your shield.
The black bat's acidic bite scratches you.
The black bat is in excellent condition.

<<4997>>
```

</details>

### Step 492: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 493: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite hits Brawlo.
Brawlo misses the black bat.
Brawlo grazes the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the black bat's attack with your shield.
The black bat's acidic bite hits you.
You miss the black bat.
You graze the black bat.
The black bat has a few scratches.

<<4988>>
```

</details>

### Step 494: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 85, port 85.
RNG trace: 85 draws in 76 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 495: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite misses Brawlo.
The black bat's acidic bite scratches Brawlo.
Brawlo grazes the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite misses you.
The black bat's acidic bite scratches you.
You graze the black bat.
The black bat has a few scratches.

<<4986>>
```

</details>

### Step 496: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 136, port 136.
RNG trace: 51 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 497: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches Brawlo.
Brawlo grazes the black bat.
Brawlo grazes the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the black bat's attack with your shield.
The black bat's acidic bite scratches you.
You graze the black bat.
You graze the black bat.
The black bat has a few scratches.

<<4983>>
```

</details>

### Step 498: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 193, port 193.
RNG trace: 57 draws in 55 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 499: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite misses Brawlo.
The black bat's acidic bite misses Brawlo.
Brawlo misses the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite misses you.
The black bat's acidic bite misses you.
You miss the black bat.
The black bat has a few scratches.

<<4983>>
```

</details>

### Step 500: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 238, port 238.
RNG trace: 45 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 501: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches Brawlo.
The black bat's acidic bite grazes Brawlo.
Brawlo hits the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches you.
The black bat's acidic bite grazes you.
The black bat dodges your attack.
You hit the black bat.
The black bat has a few scratches.

<<4977>>
```

</details>

### Step 502: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 274, port 274.
RNG trace: 36 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 503: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches Brawlo.
Brawlo grazes the black bat.
Brawlo grazes the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches you.
You block the black bat's attack with your shield.
You graze the black bat.
You graze the black bat.
The black bat has a few scratches.

<<4975>>
```

</details>

### Step 504: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 335, port 335.
RNG trace: 61 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 505: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

The black bat spits acid at Brawlo.
A sub issue vest is pitted and etched.
The black bat's blast of acid does UNSPEAKABLE things to Brawlo!

<<20>>
The black bat's acidic bite scratches Brawlo.
The black bat's acidic bite misses Brawlo.
Brawlo grazes the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

The black bat spits a stream of corrosive acid at you.
A sub issue vest is pitted and etched.
The black bat's blast of acid does UNSPEAKABLE things to you!
The black bat has a few scratches.

<<4730>>
The black bat's acidic bite scratches you.
The black bat's acidic bite misses you.
You graze the black bat.
The black bat has a few scratches.

<<4727>>
```

</details>

### Step 506: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 412, port 412.
RNG trace: 77 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 507: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 508: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 412, port 412.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 509: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A black bat flies from wall to wall leaving something hissing behind.
Harnessimp the Swordpupil is here.

<<4727>>
```

</details>

### Step 510: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 511: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 512: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 513: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 514: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 515: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 48  Full: 36  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -1 for 1 hours with bits none, level 22.

<<20>>
```

</details>

### Step 516: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 438, port 438.
RNG trace: 26 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 517: `Harnessimp: rngseed 142022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 518: `Harnessimp: load mob 7043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the scaled basilisk!

<<5000>>
```

</details>

### Step 519: `Harnessimp: string char basilisk name foe basilisk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The scaled basilisk's pound hits Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound hits you.
The scaled basilisk is in excellent condition.

<<4990>>
```

</details>

### Step 520: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 521: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 522: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 523: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound grazes Brawlo.
Brawlo hits the scaled basilisk.
Brawlo misses the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound grazes you.
You hit the scaled basilisk.
You miss the scaled basilisk.
The scaled basilisk has a few scratches.

<<4982>>
```

</details>

### Step 524: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.
RNG trace: 93 draws in 62 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 525: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound grazes Brawlo.
Brawlo grazes the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound grazes you.
You graze the scaled basilisk.
The scaled basilisk has a few scratches.

<<4977>>
```

</details>

### Step 526: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 116, port 116.
RNG trace: 23 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 527: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

The scaled basilisk breathes out a freezing cone of frost!
Brawlo turns blue and shivers.
The scaled basilisk's blast of frost <<< ERADICATES >>> Brawlo!

<<20>>
The scaled basilisk's pound grazes Brawlo.
Brawlo misses the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

The scaled basilisk breathes a freezing cone of frost over you!
A chill sinks deep into your bones.
The scaled basilisk's blast of frost <<< ERADICATES >>> you!
The scaled basilisk has a few scratches.

<<4851>>
The scaled basilisk's pound grazes you.
You miss the scaled basilisk.
The scaled basilisk has a few scratches.

<<4843>>
```

</details>

### Step 528: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 182, port 182.
RNG trace: 66 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 529: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 530: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 182, port 182.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 531: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
The scaled basilisk crawls towards you slowly.
Harnessimp the Swordpupil is here.

<<4843>>
```

</details>

### Step 532: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 533: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 534: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 536: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 537: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 48  Full: 36  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -2 for 7 hours with bits none, level 14.

<<20>>
```

</details>

### Step 538: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 209, port 209.
RNG trace: 27 draws in 27 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 539: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: chill touch

<<5000>>
```

</details>

### Step 540: `Harnessimp: rngseed 142023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 541: `Harnessimp: load mob 9235`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a baby rainbow dragon!

<<5000>>
```

</details>

### Step 542: `Harnessimp: string char rainbow name foe rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 543: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 544: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 545: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A baby rainbow dragon's pound grazes Brawlo.
Ok.
A baby rainbow dragon's pound hits Brawlo.
Brawlo hits a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound grazes you.
A baby rainbow dragon's pound hits you.
You hit a baby rainbow dragon.
A baby rainbow dragon dodges your attack.
A baby rainbow dragon has a few scratches.

<<4981>>
```

</details>

### Step 546: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 547: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.
RNG trace: 113 draws in 78 lines on both, the same.

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
RNG calls: N
A baby rainbow dragon's pound misses Brawlo.
A baby rainbow dragon trips Brawlo, sending him to the ground.
A baby rainbow dragon's trip scratches Brawlo.
Brawlo misses a baby rainbow dragon.
Brawlo misses a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound misses you.
A baby rainbow dragon trips you and you go down!
A baby rainbow dragon's trip scratches you.
You miss a baby rainbow dragon.
You miss a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4978>>
```

</details>

### Step 548: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 549: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 144, port 144.
RNG trace: 50 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
A baby rainbow dragon's pound injures Brawlo.
Brawlo grazes a baby rainbow dragon.
Brawlo misses a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound injures you.
You graze a baby rainbow dragon.
You miss a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4965>>
```

</details>

### Step 550: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 551: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 163, port 163.
RNG trace: 61 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
A baby rainbow dragon's pound hits Brawlo.
Brawlo misses a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits you.
You miss a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4959>>
```

</details>

### Step 552: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 553: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 224, port 224.
RNG trace: 20 draws in 15 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
A baby rainbow dragon's pound hits Brawlo.
Brawlo misses a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits you.
You miss a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4950>>
```

</details>

### Step 554: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes out a freezing cone of frost!
Brawlo turns blue and shivers.
A baby rainbow dragon's blast of frost does UNSPEAKABLE things to Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes a freezing cone of frost over you!
A chill sinks deep into your bones.
A baby rainbow dragon's blast of frost does UNSPEAKABLE things to you!
A baby rainbow dragon has a few scratches.

<<4719>>
```

</details>

### Step 555: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 300, port 300.
RNG trace: 81 draws in 62 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
A baby rainbow dragon's pound injures Brawlo.
Brawlo misses a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound injures you.
You miss a baby rainbow dragon.
A baby rainbow dragon dodges your attack.
A baby rainbow dragon has a few scratches.

<<4706>>
```

</details>

### Step 556: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 557: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 325, port 325.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 558: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A baby rainbow dragon plays among the elements here.
Harnessimp the Swordpupil is here.

<<4706>>
```

</details>

### Step 559: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 560: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 561: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 563: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 564: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 48  Full: 34  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 12 hours with bits none, level 15.

<<20>>
```

</details>

### Step 565: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 353, port 353.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 566: `Harnessimp: rngseed 142024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142024.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 567: `Harnessimp: load mob 7006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the slithering snake!

<<5000>>
```

</details>

### Step 568: `Harnessimp: string char snake name foe snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 569: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 570: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 571: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The slithering snake's slash misses Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The slithering snake's slash misses you.
The slithering snake is in excellent condition.

<<5000>>
```

</details>

### Step 572: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake's slash misses Brawlo.
Brawlo hits the slithering snake.
Brawlo grazes the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The slithering snake's slash misses you.
You hit the slithering snake.
You graze the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 573: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 70, port 70.
RNG trace: 70 draws in 63 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 574: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the slithering snake's attack with your shield.
You graze the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 575: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 90, port 90.
RNG trace: 53 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The slithering snake bites Brawlo!
Brawlo looks very ill.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake bites you!
You feel very sick.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 576: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 577: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 123, port 123.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 578: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
The snake slithers towards you.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 579: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 580: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 581: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 583: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 584: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 48  Full: 34  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 12 hours with bits none, level 15.

<<20>>
```

</details>

### Step 585: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 123, port 123.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 586: `Harnessimp: rngseed 142025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 587: `Harnessimp: load mob 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created someone!

<<5000>>
```

</details>

### Step 588: `Harnessimp: string char sorcerer name foe sorcerer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 589: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 590: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 591: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sorcerer fades into existence.
The sorcerer's magic misses Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer fades into existence.
The sorcerer's magic misses you.
The sorcerer is in excellent condition.

<<5000>>
```

</details>

### Step 592: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The sorcerer's magic MUTILATES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic MUTILATES you!
The sorcerer parries your attack.
The sorcerer is in excellent condition.

<<4963>>
```

</details>

### Step 593: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 61, port 61.
RNG trace: 61 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 594: `Harnessimp: switch foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
Brawlo has a few scratches.

<<6000>>
```

</details>

### Step 595: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo has a few scratches.

<<6000>>
```

</details>

### Step 596: `Harnessimp: cast teleport`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
What is left of the weaponshop [Room 2153]
A member of the Ogres wanders about here.
An ugly, scarred thug is here, looking for dogs to kick.
Brawlo has a few scratches.

<<6000>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer utters the words, 'hzrzsafh'.
The sorcerer vanishes!
The sorcerer is in excellent condition.

<<4963>>
```

</details>

### Step 597: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<6000>>
```

</details>

### Step 598: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 599: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 600: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 601: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 140, port 140.
RNG trace: 79 draws in 79 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 602: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 603: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 168, port 168.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 604: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 4963/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 48  Full: 34  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 12 hours with bits none, level 15.

<<20>>
```

</details>

### Step 605: `Harnessimp: stat char foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: foe sorcerer
Vnum: 3024  Format: new  Race: elf  Group: 0  Sex: male  Room: 2153
Count: 2  Killed: 0
Str: 20(20)  Int: 20(20)  Wis: 18(18)  Dex: 19(19)  Con: 20(20)
Hp: 6000/6000  Mana: 465/500  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 800  Gold: 10  Silver: 630  Exp: 0
Armor: pierce: -140  bash: -140  slash: -140  magic: -120
Hit: 8  Dam: 15  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 10d4  Message:  magic
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc sentinel mage warrior no_purge
Comm: prompt combine
Offense: area attack disarm fade
Immune: summon charm
Resist: charm magic weapon
Vulnerable: iron
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sorcerer
Long  description: A sorcerer is guarding the entrance.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 606: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 607: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 168, port 168.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 608: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.

<<4963>>
```

</details>

### Step 609: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 610: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 611: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 613: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the sorcerer.

<<5000>>
```

</details>

### Step 614: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 48  Full: 34  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 12 hours with bits none, level 15.

<<20>>
```

</details>

### Step 615: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 616: `Harnessimp: rngseed 142026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 617: `Harnessimp: load mob 3063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the vagabond!

<<5000>>
```

</details>

### Step 618: `Harnessimp: string char vagabond name foe vagabond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 619: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 620: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 621: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The vagabond's punch scratches Brawlo.
The vagabond's punch misses Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's punch scratches you.
The vagabond's punch misses you.
The vagabond is in excellent condition.

<<4998>>
```

</details>

### Step 622: `Harnessimp: switch foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
Brawlo has a few scratches.

<<6000>>
```

</details>

### Step 623: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo has a few scratches.

<<6000>>
```

</details>

### Step 624: `Harnessimp: dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You get your feet dirty.
Brawlo has a few scratches.

<<6000>>
```

</details>

### Step 625: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Your punch scratches Brawlo.
Brawlo grazes you.
Brawlo misses you.
Brawlo has a few scratches.

<<5992>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's punch scratches you.
You graze the vagabond.
You miss the vagabond.
The vagabond has a few scratches.

<<4995>>
```

</details>

### Step 626: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 627: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 628: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 629: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 43, port 43.
RNG trace: 68 draws in 61 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 630: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A vagabond is here, looking for victims.
Harnessimp the Swordpupil is here.

<<4995>>
```

</details>

### Step 631: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 632: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 633: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 634: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 635: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 636: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 48  Full: 34  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 12 hours with bits none, level 15.

<<20>>
```

</details>

### Step 637: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 68, port 68.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 638: `Harnessimp: flag char Brawlo plr killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 639: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 48  Full: 34  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon killer
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 12 hours with bits none, level 15.

<<20>>
```

</details>

### Step 640: `Harnessimp: rngseed 142027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142027.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 641: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<5000>>
```

</details>

### Step 642: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 643: `Harnessimp: load obj 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<5000>>
```

</details>

### Step 644: `Harnessimp: give mace foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mace to the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<5000>>
```

</details>

### Step 645: `Harnessimp: force foe wield mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The cityguard wields a mace.
Ok.
The cityguard yells 'Brawlo is a KILLER!  PROTECT THE INNOCENT!!  BANZAI!!'
The cityguard's pound injures Brawlo.
The cityguard's pound hits Brawlo.
The cityguard falls flat on her face.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.
The cityguard yells 'Brawlo is a KILLER!  PROTECT THE INNOCENT!!  BANZAI!!'
The cityguard's pound injures you.
The cityguard's pound hits you.
You evade the cityguard's bash, causing her to fall flat on her face.
The cityguard is in excellent condition.

<<4975>>
```

</details>

### Step 646: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You graze the cityguard.
The cityguard has a few scratches.

<<4965>>
```

</details>

### Step 647: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 89, port 89.
RNG trace: 89 draws in 61 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 648: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound hits you.
You graze the cityguard.
The cityguard has a few scratches.

<<4944>>
```

</details>

### Step 649: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 135, port 135.
RNG trace: 46 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 650: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo hits the cityguard.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You hit the cityguard.
You graze the cityguard.
The cityguard has a few scratches.

<<4934>>
```

</details>

### Step 651: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 188, port 188.
RNG trace: 53 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 652: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard sends Brawlo sprawling with a powerful bash.
Brawlo grazes the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard sends you sprawling with a powerful bash!
You graze the cityguard.
You miss the cityguard.
The cityguard has some small wounds and bruises.

<<4921>>
```

</details>

### Step 653: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 219, port 219.
RNG trace: 58 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 654: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You miss the cityguard.
The cityguard has some small wounds and bruises.

<<4908>>
```

</details>

### Step 655: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 262, port 262.
RNG trace: 16 draws in 13 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 656: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You hit the cityguard.
The cityguard has some small wounds and bruises.

<<4899>>
```

</details>

### Step 657: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 315, port 315.
RNG trace: 53 draws in 46 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 658: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
The cityguard has some small wounds and bruises.

<<4888>>
```

</details>

### Step 659: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 364, port 364.
RNG trace: 49 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 660: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
The cityguard's pound injures you.
The cityguard parries your attack.
You hit the cityguard.
The cityguard has some small wounds and bruises.

<<4874>>
```

</details>

### Step 661: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 393, port 393.
RNG trace: 59 draws in 55 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 662: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
The cityguard sends Brawlo sprawling with a powerful bash.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
The cityguard sends you sprawling with a powerful bash!
You graze the cityguard.
The cityguard has some small wounds and bruises.

<<4857>>
```

</details>

### Step 663: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 443, port 443.
RNG trace: 20 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 664: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
The cityguard parries your attack.
The cityguard has some small wounds and bruises.

<<4845>>
```

</details>

### Step 665: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 486, port 486.
RNG trace: 43 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 666: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound hits you.
You miss the cityguard.
You miss the cityguard.
The cityguard has some small wounds and bruises.

<<4825>>
```

</details>

### Step 667: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 538, port 538.
RNG trace: 52 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 668: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound grazes Brawlo.
The cityguard's pound injures Brawlo.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound grazes you.
The cityguard's pound injures you.
You hit the cityguard.
The cityguard has some small wounds and bruises.

<<4804>>
```

</details>

### Step 669: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 564, port 564.
RNG trace: 50 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 670: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You graze the cityguard.
You miss the cityguard.
The cityguard has some small wounds and bruises.

<<4793>>
```

</details>

### Step 671: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 615, port 615.
RNG trace: 27 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 672: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You miss the cityguard.
The cityguard has some small wounds and bruises.

<<4793>>
```

</details>

### Step 673: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 661, port 661.
RNG trace: 46 draws in 39 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 674: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound hits you.
You graze the cityguard.
The cityguard has quite a few wounds.

<<4772>>
```

</details>

### Step 675: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 714, port 714.
RNG trace: 53 draws in 46 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 676: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You graze the cityguard.
The cityguard has quite a few wounds.

<<4758>>
```

</details>

### Step 677: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 735, port 735.
RNG trace: 47 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 678: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound hits you.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4739>>
```

</details>

### Step 679: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 783, port 783.
RNG trace: 22 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 680: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo hits the cityguard.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You hit the cityguard.
You graze the cityguard.
The cityguard has quite a few wounds.

<<4728>>
```

</details>

### Step 681: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 845, port 845.
RNG trace: 62 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 682: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You block the cityguard's attack with your shield.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4728>>
```

</details>

### Step 683: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 891, port 891.
RNG trace: 46 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 684: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
The cityguard's pound hits you.
You graze the cityguard.
The cityguard has quite a few wounds.

<<4719>>
```

</details>

### Step 685: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 917, port 917.
RNG trace: 55 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 686: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4705>>
```

</details>

### Step 687: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 962, port 962.
RNG trace: 16 draws in 13 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 688: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo grazes the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You graze the cityguard.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4705>>
```

</details>

### Step 689: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1015, port 1015.
RNG trace: 53 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 690: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
The cityguard parries your attack.
The cityguard has quite a few wounds.

<<4691>>
```

</details>

### Step 691: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1057, port 1057.
RNG trace: 42 draws in 39 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 692: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound hits Brawlo.
The cityguard sends Brawlo sprawling with a powerful bash.
Brawlo misses the cityguard.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound hits you.
The cityguard sends you sprawling with a powerful bash!
You miss the cityguard.
You graze the cityguard.
The cityguard has quite a few wounds.

<<4667>>
```

</details>

### Step 693: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1094, port 1094.
RNG trace: 67 draws in 57 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 694: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound injures Brawlo.
Brawlo misses the cityguard.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound injures you.
You miss the cityguard.
You graze the cityguard.
The cityguard has quite a few wounds.

<<4645>>
```

</details>

### Step 695: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1151, port 1151.
RNG trace: 27 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 696: `Harnessimp: pardon Brawlo killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Killer flag removed.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You are no longer a KILLER.
The cityguard has quite a few wounds.

<<4645>>
```

</details>

### Step 697: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 698: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1151, port 1151.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 699: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A cityguard stands here.
Harnessimp the Swordpupil is here.

<<4652>>
```

</details>

### Step 700: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 701: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 702: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 704: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 705: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 46  Full: 30  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 10 hours with bits none, level 15.

<<20>>
```

</details>

### Step 706: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1189, port 1189.
RNG trace: 38 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 707: `Harnessimp: flag char Brawlo plr thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 708: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 46  Full: 30  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon thief
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 10 hours with bits none, level 15.

<<20>>
```

</details>

### Step 709: `Harnessimp: rngseed 142028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 710: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<5000>>
```

</details>

### Step 711: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 712: `Harnessimp: load obj 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<5000>>
```

</details>

### Step 713: `Harnessimp: give mace foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mace to the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<5000>>
```

</details>

### Step 714: `Harnessimp: force foe wield mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard wields a mace.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<5000>>
```

</details>

### Step 715: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard yells 'Brawlo is a THIEF!  PROTECT THE INNOCENT!!  BANZAI!!'
The cityguard's pound misses Brawlo.

<<20>>
The cityguard's pound hits Brawlo.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

The cityguard yells 'Brawlo is a THIEF!  PROTECT THE INNOCENT!!  BANZAI!!'
The cityguard's pound misses you.
The cityguard is in excellent condition.

<<5000>>
The cityguard's pound hits you.
You hit the cityguard.
The cityguard has a few scratches.

<<4990>>
```

</details>

### Step 716: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 72, port 72.
RNG trace: 72 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 717: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
You hit the cityguard.
The cityguard has a few scratches.

<<4979>>
```

</details>

### Step 718: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 122, port 122.
RNG trace: 50 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 719: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You graze the cityguard.
The cityguard has a few scratches.

<<4979>>
```

</details>

### Step 720: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 172, port 172.
RNG trace: 50 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 721: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard parries your attack.
The cityguard has a few scratches.

<<4967>>
```

</details>

### Step 722: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 192, port 192.
RNG trace: 20 draws in 14 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 723: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo misses the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You miss the cityguard.
You miss the cityguard.
The cityguard has a few scratches.

<<4967>>
```

</details>

### Step 724: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 243, port 243.
RNG trace: 51 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 725: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
The cityguard has a few scratches.

<<4957>>
```

</details>

### Step 726: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 295, port 295.
RNG trace: 52 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 727: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
You miss the cityguard.
The cityguard has a few scratches.

<<4948>>
```

</details>

### Step 728: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 349, port 349.
RNG trace: 54 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 729: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
You graze the cityguard.
The cityguard has some small wounds and bruises.

<<4936>>
```

</details>

### Step 730: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 375, port 375.
RNG trace: 26 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 731: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard parries your attack.
You graze the cityguard.
The cityguard has some small wounds and bruises.

<<4927>>
```

</details>

### Step 732: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 428, port 428.
RNG trace: 53 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 733: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound misses Brawlo.
The cityguard falls flat on her face.
Brawlo injures the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound misses you.
You evade the cityguard's bash, causing her to fall flat on her face.
You injure the cityguard.
The cityguard has some small wounds and bruises.

<<4927>>
```

</details>

### Step 734: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 477, port 477.
RNG trace: 49 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 735: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound grazes Brawlo.
The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound grazes you.
The cityguard's pound hits you.
You graze the cityguard.
You graze the cityguard.
The cityguard has some small wounds and bruises.

<<4907>>
```

</details>

### Step 736: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 535, port 535.
RNG trace: 58 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 737: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound injures Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound injures you.
The cityguard parries your attack.
The cityguard has some small wounds and bruises.

<<4883>>
```

</details>

### Step 738: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 555, port 555.
RNG trace: 20 draws in 14 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 739: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound hits you.
You miss the cityguard.
The cityguard has some small wounds and bruises.

<<4862>>
```

</details>

### Step 740: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 608, port 608.
RNG trace: 53 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 741: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo grazes the cityguard.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You graze the cityguard.
You hit the cityguard.
The cityguard has quite a few wounds.

<<4848>>
```

</details>

### Step 742: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 661, port 661.
RNG trace: 53 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 743: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard sends Brawlo sprawling with a powerful bash.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard sends you sprawling with a powerful bash!
You miss the cityguard.
The cityguard has quite a few wounds.

<<4835>>
```

</details>

### Step 744: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 706, port 706.
RNG trace: 45 draws in 40 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 745: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4825>>
```

</details>

### Step 746: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 721, port 721.
RNG trace: 15 draws in 11 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 747: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4816>>
```

</details>

### Step 748: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 766, port 766.
RNG trace: 45 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 749: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo misses the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You miss the cityguard.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4806>>
```

</details>

### Step 750: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 823, port 823.
RNG trace: 57 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 751: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4799>>
```

</details>

### Step 752: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 882, port 882.
RNG trace: 59 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 753: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4786>>
```

</details>

### Step 754: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 898, port 898.
RNG trace: 16 draws in 13 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 755: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo grazes the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You graze the cityguard.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4776>>
```

</details>

### Step 756: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 952, port 952.
RNG trace: 54 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 757: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4763>>
```

</details>

### Step 758: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 993, port 993.
RNG trace: 41 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 759: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo hits the cityguard.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You hit the cityguard.
You hit the cityguard.
The cityguard has quite a few wounds.

<<4752>>
```

</details>

### Step 760: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1046, port 1046.
RNG trace: 53 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 761: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
The cityguard's pound hits Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
The cityguard's pound hits you.
The cityguard parries your attack.
The cityguard has quite a few wounds.

<<4730>>
```

</details>

### Step 762: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1071, port 1071.
RNG trace: 25 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 763: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo grazes the cityguard.
Brawlo misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You graze the cityguard.
You miss the cityguard.
The cityguard has quite a few wounds.

<<4730>>
```

</details>

### Step 764: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1127, port 1127.
RNG trace: 56 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 765: `Harnessimp: pardon Brawlo thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Thief flag removed.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You are no longer a THIEF.
The cityguard has quite a few wounds.

<<4730>>
```

</details>

### Step 766: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 767: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1127, port 1127.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 768: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A cityguard stands here.
Harnessimp the Swordpupil is here.

<<4730>>
```

</details>

### Step 769: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 770: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 771: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 772: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 773: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 774: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 45  Full: 28  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 9 hours with bits none, level 15.

<<20>>
```

</details>

### Step 775: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1157, port 1157.
RNG trace: 30 draws in 30 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 776: `Harnessimp: flag char Brawlo plr killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 777: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 45  Full: 28  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon killer
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 9 hours with bits none, level 15.

<<20>>
```

</details>

### Step 778: `Harnessimp: rngseed 142029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 779: `Harnessimp: load mob 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Hassan!

<<5000>>
```

</details>

### Step 780: `Harnessimp: string char hassan name foe hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 781: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text

Hassan yells 'Brawlo is a KILLER!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!'
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan trips Brawlo, sending him to the ground.
Hassan's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (14 lines).

<details><summary>output</summary>

```text

Hassan yells 'Brawlo is a KILLER!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!'
Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan trips you and you go down!
Hassan's trip scratches you.
Hassan parries your attack.
Hassan is in excellent condition.

<<4709>>
```

</details>

### Step 782: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.
RNG trace: 103 draws in 73 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 783: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan parries your attack.
Hassan is in excellent condition.

<<4567>>
```

</details>

### Step 784: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 178, port 178.
RNG trace: 75 draws in 54 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 785: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan gets a wild look in his eyes.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan gets a wild look in his eyes.
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<4373>>
```

</details>

### Step 786: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 230, port 230.
RNG trace: 52 draws in 30 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 787: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan trips Brawlo, sending him to the ground.
Hassan's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan trips you and you go down!
Hassan's trip scratches you.
Hassan dodges your attack.
Hassan is in excellent condition.

<<4161>>
```

</details>

### Step 788: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 307, port 307.
RNG trace: 77 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 789: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan parries your attack.
Hassan is in excellent condition.

<<4055>>
```

</details>

### Step 790: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 368, port 368.
RNG trace: 61 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 791: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3900>>
```

</details>

### Step 792: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 432, port 432.
RNG trace: 64 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 793: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan trips Brawlo, sending him to the ground.
Hassan's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan trips you and you go down!
Hassan's trip scratches you.
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3738>>
```

</details>

### Step 794: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 483, port 483.
RNG trace: 51 draws in 30 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 795: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
You miss Hassan.
Hassan is in excellent condition.

<<3631>>
```

</details>

### Step 796: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 536, port 536.
RNG trace: 53 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 797: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's kick maims Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's kick maims you!
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3438>>
```

</details>

### Step 798: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 604, port 604.
RNG trace: 68 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 799: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3279>>
```

</details>

### Step 800: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 669, port 669.
RNG trace: 65 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 801: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3174>>
```

</details>

### Step 802: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 699, port 699.
RNG trace: 30 draws in 19 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 803: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3067>>
```

</details>

### Step 804: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 758, port 758.
RNG trace: 59 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 805: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush misses Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan's crush misses you.
Hassan parries your attack.
Hassan is in excellent condition.

<<2967>>
```

</details>

### Step 806: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 827, port 827.
RNG trace: 69 draws in 54 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 807: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan trips Brawlo, sending him to the ground.
Hassan's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan trips you and you go down!
Hassan's trip scratches you.
Hassan dodges your attack.
Hassan is in excellent condition.

<<2806>>
```

</details>

### Step 808: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 891, port 891.
RNG trace: 64 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 809: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
Hassan is in excellent condition.

<<2705>>
```

</details>

### Step 810: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 915, port 915.
RNG trace: 24 draws in 15 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 811: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<2496>>
```

</details>

### Step 812: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 995, port 995.
RNG trace: 80 draws in 57 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 813: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's kick injures Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan's kick injures you.
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<2273>>
```

</details>

### Step 814: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1075, port 1075.
RNG trace: 80 draws in 59 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 815: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
You miss Hassan.
Hassan is in excellent condition.

<<2114>>
```

</details>

### Step 816: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1147, port 1147.
RNG trace: 72 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 817: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan dodges your attack.
Hassan is in excellent condition.

<<1957>>
```

</details>

### Step 818: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1185, port 1185.
RNG trace: 38 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 819: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush misses Brawlo.
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush misses you.
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<1853>>
```

</details>

### Step 820: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1257, port 1257.
RNG trace: 72 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 821: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<1748>>
```

</details>

### Step 822: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1324, port 1324.
RNG trace: 67 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 823: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan sends Brawlo sprawling with a powerful bash.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan sends you sprawling with a powerful bash!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<1636>>
```

</details>

### Step 824: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1390, port 1390.
RNG trace: 66 draws in 54 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 825: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
You miss Hassan.
Hassan parries your attack.
Hassan is in excellent condition.

<<1481>>
```

</details>

### Step 826: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1428, port 1428.
RNG trace: 38 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 827: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan sends Brawlo sprawling with a powerful bash.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan sends you sprawling with a powerful bash!
Hassan parries your attack.
Hassan is in excellent condition.

<<1313>>
```

</details>

### Step 828: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1495, port 1495.
RNG trace: 67 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 829: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
You sure are BLEEDING!
Hassan dodges your attack.
Hassan is in excellent condition.

<<1208>>
```

</details>

### Step 830: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1547, port 1547.
RNG trace: 52 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 831: `Harnessimp: pardon Brawlo killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Killer flag removed.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You are no longer a KILLER.
Hassan is in excellent condition.

<<1208>>
```

</details>

### Step 832: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 833: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1547, port 1547.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 834: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Hassan is here, waiting to dispense some justice.
Harnessimp the Swordpupil is here.

<<1208>>
```

</details>

### Step 835: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 836: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 837: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 838: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 839: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges Hassan.

<<5000>>
```

</details>

### Step 840: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 44  Full: 26  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 8 hours with bits none, level 15.

<<20>>
```

</details>

### Step 841: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1572, port 1572.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 842: `Harnessimp: flag char Brawlo plr thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 843: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 44  Full: 26  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon thief
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 8 hours with bits none, level 15.

<<20>>
```

</details>

### Step 844: `Harnessimp: rngseed 142030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 845: `Harnessimp: load mob 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Hassan!

<<5000>>
```

</details>

### Step 846: `Harnessimp: string char hassan name foe hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 847: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan yells 'Brawlo is a THIEF!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!'
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush misses Brawlo.
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan yells 'Brawlo is a THIEF!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!'
Hassan's crush DISMEMBERS you!
Hassan's crush misses you.
Hassan's crush DISMEMBERS you!
Hassan is in excellent condition.

<<4905>>
```

</details>

### Step 848: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 51, port 51.
RNG trace: 51 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 849: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan's crush DISMEMBERS you!
Hassan parries your attack.
Hassan is in excellent condition.

<<4761>>
```

</details>

### Step 850: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 91, port 91.
RNG trace: 40 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 851: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's kick grazes Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's kick grazes you.
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<4661>>
```

</details>

### Step 852: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 157, port 157.
RNG trace: 66 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 853: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan's crush DISMEMBERS you!
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<4469>>
```

</details>

### Step 854: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 234, port 234.
RNG trace: 77 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 855: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan dodges your attack.
Hassan is in excellent condition.

<<4374>>
```

</details>

### Step 856: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 296, port 296.
RNG trace: 62 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 857: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan parries your attack.
Hassan is in excellent condition.

<<4234>>
```

</details>

### Step 858: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 331, port 331.
RNG trace: 35 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 859: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<4145>>
```

</details>

### Step 860: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 406, port 406.
RNG trace: 75 draws in 54 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 861: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's kick mauls Brawlo.
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's kick mauls you.
Hassan dodges your attack.
You miss Hassan.
Hassan is in excellent condition.

<<4028>>
```

</details>

### Step 862: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 474, port 474.
RNG trace: 68 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 863: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan gets a wild look in his eyes.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan gets a wild look in his eyes.
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3934>>
```

</details>

### Step 864: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 537, port 537.
RNG trace: 63 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 865: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan parries your attack.
Hassan dodges your attack.
Hassan is in excellent condition.

<<3829>>
```

</details>

### Step 866: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 575, port 575.
RNG trace: 38 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 867: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<3673>>
```

</details>

### Step 868: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 640, port 640.
RNG trace: 65 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 869: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
Hassan is in excellent condition.

<<3569>>
```

</details>

### Step 870: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 692, port 692.
RNG trace: 52 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 871: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan parries your attack.
Hassan dodges your attack.
Hassan is in excellent condition.

<<3462>>
```

</details>

### Step 872: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 744, port 744.
RNG trace: 52 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 873: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan trips Brawlo, sending him to the ground.
Hassan's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan trips you and you go down!
Hassan's trip scratches you.
Hassan dodges your attack.
Hassan is in excellent condition.

<<3300>>
```

</details>

### Step 874: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 786, port 786.
RNG trace: 42 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 875: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan parries your attack.
Hassan dodges your attack.
Hassan is in excellent condition.

<<3142>>
```

</details>

### Step 876: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 853, port 853.
RNG trace: 67 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 877: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
You miss Hassan.
Hassan parries your attack.
Hassan is in excellent condition.

<<2989>>
```

</details>

### Step 878: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 924, port 924.
RNG trace: 71 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 879: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's kick hits Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan's kick hits you.
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<2825>>
```

</details>

### Step 880: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 992, port 992.
RNG trace: 68 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 881: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
Hassan is in excellent condition.

<<2723>>
```

</details>

### Step 882: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1029, port 1029.
RNG trace: 37 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 883: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush misses Brawlo.
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush misses you.
Hassan's crush MASSACRES you!
Hassan dodges your attack.
Hassan dodges your attack.
Hassan is in excellent condition.

<<2617>>
```

</details>

### Step 884: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1088, port 1088.
RNG trace: 59 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 885: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan dodges your attack.
Hassan is in excellent condition.

<<2458>>
```

</details>

### Step 886: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1153, port 1153.
RNG trace: 65 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 887: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<2353>>
```

</details>

### Step 888: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1211, port 1211.
RNG trace: 58 draws in 46 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 889: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan dodges your attack.
Hassan is in excellent condition.

<<2198>>
```

</details>

### Step 890: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1248, port 1248.
RNG trace: 37 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 891: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
Hassan dodges your attack.
Hassan is in excellent condition.

<<1983>>
```

</details>

### Step 892: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1329, port 1329.
RNG trace: 81 draws in 59 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 893: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's kick MUTILATES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's kick MUTILATES you!
You miss Hassan.
Hassan parries your attack.
Hassan is in excellent condition.

<<1787>>
```

</details>

### Step 894: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1394, port 1394.
RNG trace: 65 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 895: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
You miss Hassan.
Hassan is in excellent condition.

<<1632>>
```

</details>

### Step 896: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1463, port 1463.
RNG trace: 69 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 897: `Harnessimp: pardon Brawlo thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Thief flag removed.
Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan's kick devastates Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

You are no longer a THIEF.
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan's kick devastates you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<1496>>
```

</details>

### Step 898: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 899: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1499, port 1499.
RNG trace: 36 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 900: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Hassan is here, waiting to dispense some justice.
Harnessimp the Swordpupil is here.

<<1496>>
```

</details>

### Step 901: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 902: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 903: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 905: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges Hassan.

<<5000>>
```

</details>

### Step 906: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 43  Full: 24  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 7 hours with bits none, level 14.

<<20>>
```

</details>

### Step 907: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1499, port 1499.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 908: `Harnessimp: set char Brawlo align -800`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 909: `Harnessimp: rngseed 142031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 910: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<5000>>
```

</details>

### Step 911: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 912: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 913: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 914: `Harnessimp: set char foe align 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 915: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo hits the beggar.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
You hit the beggar.
You graze the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 916: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 917: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo grazes the beggar.

<<20>>
The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard falls flat on her face.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
You graze the beggar.
The beggar has a few scratches.

<<4999>>
The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
You block the cityguard's attack with your shield.
You evade the cityguard's bash, causing her to fall flat on her face.
The beggar has a few scratches.

<<4999>>
```

</details>

### Step 918: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 131, port 131.
RNG trace: 131 draws in 106 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 919: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits you.
You block the beggar's attack with your shield.
You graze the beggar.
The beggar has a few scratches.

<<4988>>
```

</details>

### Step 920: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 157, port 157.
RNG trace: 26 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 921: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
The beggar's beating misses you.
You graze the beggar.
The beggar has a few scratches.

<<4988>>
```

</details>

### Step 922: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 213, port 213.
RNG trace: 56 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 923: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's punch grazes Brawlo.
Brawlo misses the beggar.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch grazes you.
You block the beggar's attack with your shield.
You miss the beggar.
You miss the beggar.
The beggar has a few scratches.

<<4980>>
```

</details>

### Step 924: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 274, port 274.
RNG trace: 61 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 925: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits Brawlo.
The cityguard's punch misses Brawlo.
The beggar's beating scratches Brawlo.
The beggar's trip misses Brawlo.
Brawlo grazes the beggar.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits you.
The cityguard's punch misses you.
The beggar's beating scratches you.
The beggar's trip misses you.
You graze the beggar.
You miss the beggar.
The beggar has a few scratches.

<<4967>>
```

</details>

### Step 926: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 339, port 339.
RNG trace: 65 draws in 58 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 927: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits Brawlo.
Brawlo misses the beggar.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits you.
You block the beggar's attack with your shield.
You miss the beggar.
You graze the beggar.
The beggar has a few scratches.

<<4955>>
```

</details>

### Step 928: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 369, port 369.
RNG trace: 30 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 929: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<4955>>
```

</details>

### Step 930: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 931: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 401, port 401.
RNG trace: 32 draws in 32 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 932: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.

<<4955>>
```

</details>

### Step 933: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 934: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 935: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 936: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 937: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 938: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: -800  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 42  Full: 22  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 6 hours with bits none, level 14.

<<20>>
```

</details>

### Step 939: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 401, port 401.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 940: `Harnessimp: set char Brawlo align 800`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 941: `Harnessimp: rngseed 142032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 942: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<5000>>
```

</details>

### Step 943: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 944: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 945: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 946: `Harnessimp: set char foe align -900`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 947: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You graze the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 948: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 949: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Brawlo.
Brawlo grazes the beggar.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
The beggar's trip misses you.
You graze the beggar.
You graze the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 950: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 91, port 91.
RNG trace: 91 draws in 63 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 951: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard's punch hits the beggar.

<<20>>
The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
Brawlo grazes the beggar.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (14 lines).

<details><summary>output</summary>

```text

The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard's punch hits the beggar.
The beggar has a few scratches.

<<5000>>
The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
You dodge the beggar's attack.
You graze the beggar.
You graze the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 952: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 168, port 168.
RNG trace: 77 draws in 63 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 953: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The beggar's beating scratches Brawlo.
The beggar's trip misses Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The beggar's beating scratches you.
The beggar's trip misses you.
You graze the beggar.
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 954: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 226, port 226.
RNG trace: 58 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 955: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
Brawlo hits the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
You dodge the beggar's attack.
You hit the beggar.
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 956: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 277, port 277.
RNG trace: 51 draws in 45 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 957: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The cityguard's punch grazes the beggar.
The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The cityguard's punch grazes the beggar.
The beggar's beating misses you.
You graze the beggar.
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 958: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 318, port 318.
RNG trace: 41 draws in 30 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 959: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
The cityguard gets a wild look in her eyes.
The beggar's beating misses Brawlo.
Brawlo grazes the beggar.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
The cityguard gets a wild look in her eyes.
The beggar's beating misses you.
You graze the beggar.
You graze the beggar.
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 960: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 398, port 398.
RNG trace: 80 draws in 66 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 961: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<4996>>
```

</details>

### Step 962: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 963: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 398, port 398.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 964: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.

<<4996>>
```

</details>

### Step 965: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 966: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 967: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<5000>>
```

</details>

### Step 969: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 970: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 800  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 42  Full: 22  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 6 hours with bits none, level 14.

<<20>>
```

</details>

### Step 971: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 426, port 426.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 972: `Harnessimp: set char Brawlo align 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 973: `Harnessimp: advance Brawlo 35`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 35.

<<5000>>
```

</details>

### Step 974: `Harnessimp: set char Brawlo hp 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 975: `Harnessimp: set char Brawlo gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 976: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 977: `Harnessimp: goto 3728`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Arena [Room 3728]
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<5000>>
```

</details>

### Step 978: `Harnessimp: rngseed 142033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142033.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 979: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 980: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 981: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 982: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the thief.

<<20>>
```

</details>

### Step 983: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The thief wields a dagger.
Ok.

<<20>>
```

</details>

### Step 984: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Arena
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 985: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 986: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.
RNG trace: 133 draws in 108 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 987: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief's backstab mauls Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The thief's backstab mauls you.
The thief is in excellent condition.

<<4977>>
You dodge the thief's attack.
The thief dodges your attack.
The thief is in excellent condition.

<<4977>>
```

</details>

### Step 988: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.
RNG trace: 50 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 989: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the thief.
Brawlo grazes the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You dodge the thief's attack.
The thief dodges your attack.
You injure the thief.
You graze the thief.
The thief has a few scratches.

<<4977>>
```

</details>

### Step 990: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 146, port 146.
RNG trace: 59 draws in 55 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 991: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo's coin purse is ripped apart!
Brawlo misses the thief.
Brawlo mauls the thief.
Brawlo grazes the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The thief rips apart your coin purse, spilling your gold!
You block the thief's attack with your shield.
You block the thief's attack with your shield.
You miss the thief.
You maul the thief.
You graze the thief.
The thief has a few scratches.

<<4985>>
```

</details>

### Step 992: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 225, port 225.
RNG trace: 79 draws in 64 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 993: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
The thief dodges your attack.
The thief dodges your attack.
The thief has a few scratches.

<<4985>>
```

</details>

### Step 994: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 250, port 250.
RNG trace: 25 draws in 19 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 995: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab misses Brawlo.
Brawlo mauls the thief.
Brawlo misses the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The thief's stab misses you.
You dodge the thief's attack.
You maul the thief.
You miss the thief.
The thief dodges your attack.
The thief has some small wounds and bruises.

<<4985>>
```

</details>

### Step 996: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 310, port 310.
RNG trace: 60 draws in 55 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 997: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo MUTILATES the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You MUTILATE the thief!
The thief has some small wounds and bruises.

<<4985>>
```

</details>

### Step 998: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 358, port 358.
RNG trace: 48 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 999: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo injures the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You injure the thief.
The thief has quite a few wounds.

<<4985>>
```

</details>

### Step 1000: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 401, port 401.
RNG trace: 43 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1001: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo grazes the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You graze the thief.
The thief has quite a few wounds.

<<4974>>
```

</details>

### Step 1002: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 419, port 419.
RNG trace: 18 draws in 16 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1003: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's stab misses Brawlo.
Brawlo injures the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab misses you.
You injure the thief.
The thief has quite a few wounds.

<<4974>>
```

</details>

### Step 1004: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 466, port 466.
RNG trace: 47 draws in 44 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1005: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<4974>>
```

</details>

### Step 1006: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 494, port 494.
RNG trace: 28 draws in 29 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1007: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1008: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<4974>>
```

</details>

### Step 1009: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

### Step 1011: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 1012: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 900  Silver: 0  Exp: 35000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 41  Full: 20  Drunk: 0
Carry number: 4  Carry weight: 47
Age: 17  Played: 0  Last Level: 0  Timer: 1
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 5 hours with bits none, level 14.

<<20>>
```

</details>

### Step 1013: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 494, port 494.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1014: `Harnessimp: rngseed 142034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1015: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1016: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1017: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1018: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the thief.

<<20>>
```

</details>

### Step 1019: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The thief wields a dagger.
Ok.

<<20>>
```

</details>

### Step 1020: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Arena
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 1021: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief's backstab decimates Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's backstab decimates you!
The thief is in excellent condition.

<<4972>>
```

</details>

### Step 1022: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 64, port 64.
RNG trace: 64 draws in 61 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1023: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the thief.
Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You injure the thief.
You hit the thief.
The thief has a few scratches.

<<4972>>
```

</details>

### Step 1024: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 88, port 88.
RNG trace: 24 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1025: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo decimates the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
The thief's stab hits you.
The thief dodges your attack.
You decimate the thief!
The thief has some small wounds and bruises.

<<4963>>
```

</details>

### Step 1026: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 147, port 147.
RNG trace: 59 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1027: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief trips Brawlo, sending him to the ground.
The thief's trip scratches Brawlo.
Brawlo injures the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the thief's attack with your shield.
The thief trips you and you go down!
The thief's trip scratches you.
You injure the thief.
The thief has some small wounds and bruises.

<<4959>>
```

</details>

### Step 1028: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 198, port 198.
RNG trace: 51 draws in 48 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1029: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the thief.
Brawlo mauls the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You maul the thief.
You maul the thief.
The thief has quite a few wounds.

<<4959>>
```

</details>

### Step 1030: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 248, port 248.
RNG trace: 50 draws in 46 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1031: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
The thief trips Brawlo, sending him to the ground.
The thief's trip grazes Brawlo.
Brawlo wounds the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
The thief trips you and you go down!
The thief's trip grazes you.
You wound the thief.
The thief has quite a few wounds.

<<4943>>
```

</details>

### Step 1032: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 270, port 270.
RNG trace: 22 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1033: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<4943>>
```

</details>

### Step 1034: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 302, port 302.
RNG trace: 32 draws in 33 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1035: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1036: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<4943>>
```

</details>

### Step 1037: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1038: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1039: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 1040: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 900  Silver: 0  Exp: 35000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 41  Full: 20  Drunk: 0
Carry number: 4  Carry weight: 47
Age: 17  Played: 0  Last Level: 0  Timer: 1
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 5 hours with bits none, level 14.

<<20>>
```

</details>

### Step 1041: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 302, port 302.
RNG trace: 29 draws in 29 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1042: `Harnessimp: rngseed 142035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1043: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1044: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1045: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1046: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the thief.

<<20>>
```

</details>

### Step 1047: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The thief wields a dagger.
Ok.

<<20>>
```

</details>

### Step 1048: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Arena
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 1049: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief's backstab decimates Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's backstab decimates you!
The thief is in excellent condition.

<<4972>>
```

</details>

### Step 1050: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 40, port 40.
RNG trace: 40 draws in 36 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1051: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo wounds the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You wound the thief.
The thief has a few scratches.

<<4963>>
```

</details>

### Step 1052: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 58, port 58.
RNG trace: 18 draws in 16 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1053: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo grazes the thief.
Brawlo MUTILATES the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You graze the thief.
You MUTILATE the thief!
The thief has some small wounds and bruises.

<<4952>>
```

</details>

### Step 1054: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 113, port 113.
RNG trace: 55 draws in 50 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1055: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<4962>>
```

</details>

### Step 1056: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 148, port 148.
RNG trace: 35 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1057: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1058: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<4962>>
```

</details>

### Step 1059: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

### Step 1061: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 1062: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 900  Silver: 0  Exp: 35000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 40  Full: 18  Drunk: 0
Carry number: 4  Carry weight: 47
Age: 17  Played: 0  Last Level: 0  Timer: 2
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 4 hours with bits none, level 13.

<<20>>
```

</details>

### Step 1063: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 148, port 148.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1064: `Harnessimp: rngseed 142036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1065: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1066: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1067: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Arena
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 1068: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1069: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 38, port 38.
RNG trace: 38 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1070: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo yells 'Help! I am being attacked by the thief!'

<<20>>
The thief's stab mauls Brawlo.
Brawlo mauls the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

You yell 'Help! I am being attacked by the thief!'
You dodge the thief's attack.
The thief is in excellent condition.

<<5000>>
The thief's stab mauls you.
You dodge the thief's attack.
You maul the thief.
The thief has a few scratches.

<<4978>>
```

</details>

### Step 1071: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 121, port 121.
RNG trace: 83 draws in 59 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1072: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wounds the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You wound the thief.
The thief has a few scratches.

<<4978>>
```

</details>

### Step 1073: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 172, port 172.
RNG trace: 51 draws in 42 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1074: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo decimates the thief!
Brawlo injures the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You decimate the thief!
You injure the thief.
The thief has some small wounds and bruises.

<<4978>>
```

</details>

### Step 1075: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 239, port 239.
RNG trace: 67 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1076: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab wounds Brawlo.
Brawlo grazes the thief.
Brawlo devastates the thief!
Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The thief's stab wounds you.
You graze the thief.
You devastate the thief!
You hit the thief.
The thief has quite a few wounds.

<<4958>>
```

</details>

### Step 1077: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 288, port 288.
RNG trace: 49 draws in 31 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1078: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<4958>>
```

</details>

### Step 1079: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 319, port 319.
RNG trace: 31 draws in 32 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1080: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1081: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<4958>>
```

</details>

### Step 1082: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

### Step 1084: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<5000>>
```

</details>

### Step 1085: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 900  Silver: 0  Exp: 35000
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
Hit: 0  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 40  Full: 18  Drunk: 0
Carry number: 4  Carry weight: 47
Age: 17  Played: 0  Last Level: 0  Timer: 2
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -3 for 4 hours with bits none, level 13.

<<20>>
```

</details>

### Step 1086: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 347, port 347.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1087: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Baron of Meteors is here.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<5000>>
```

</details>

### Step 1088: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 1089: `Brawlo: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Brawlo the Baron of Meteors, level 35, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 5000/5000 hit, 168/168 mana, 304/304 movement.
You have 39 practices and 37 training sessions.
You are carrying 4/80 items with weight 47/217 pounds.
Str: 16(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 35000 exp, and have 900 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 96  bash: 96  slash: 96  magic: 100
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Hitroll: 0  Damroll: 0.
Alignment: 0.  You are neutral.

<<5000>>
```

</details>

### Step 1090: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 104 draws in 104 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
