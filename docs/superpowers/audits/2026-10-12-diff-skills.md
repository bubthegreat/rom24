# Differential run: `skills`

| | |
|---|---|
| Scenario | `skills` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 2 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 10 |
| Steps | 1657, 3091 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Pilfer | 13 / 13 |  | telnet |
| 7 | Pilfer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Brawler | 13 / 13 |  | telnet |
| 9 | Brawler: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Targo | 13 / 13 |  | telnet |
| 11 | Targo: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: rngseed 137000 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: guild Pilfer rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 16 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Pilfer: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: transfer Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Brawler: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: transfer Targo | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Targo: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 23 | Harnessimp: rngseed 138000 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: advance Pilfer 10 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: set skill Pilfer all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: advance Brawler 10 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: set skill Brawler all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: advance Targo 10 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: set skill Targo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 125 / 125 | same |
| 41 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 125 / 125 | same |
| 42 | Harnessimp: rngseed 138001 | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22 / 22 | same |
| 49 | Harnessimp: rngseed 138002 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Pilfer: backstab beggar | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 53 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20 / 20 | same |
| 54 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 58 | Harnessimp: rngseed 138003 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Pilfer: backstab | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 63 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 66 | Harnessimp: rngseed 138004 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20 / 20 | same |
| 73 | Harnessimp: rngseed 138005 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Brawler: bash beggar | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Brawler: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 77 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 78 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 41 / 41 | same |
| 82 | Harnessimp: rngseed 138006 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Brawler: bash | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 87 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 93 | Harnessimp: rngseed 138007 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 100 | Harnessimp: rngseed 138008 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Pilfer: dirt beggar | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 104 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 36 / 36 | same |
| 105 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 36 / 36 | same |
| 109 | Harnessimp: rngseed 138009 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Pilfer: dirt | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 114 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 117 | Harnessimp: rngseed 138010 | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: give bread Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24 / 24 | same |
| 121 | Harnessimp: rngseed 138011 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Pilfer: envenom bread | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 125 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 126 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Pilfer: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 131 | Harnessimp: rngseed 138012 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Pilfer: envenom dagger | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 56 / 56 | same |
| 136 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 56 / 56 | same |
| 139 | Harnessimp: rngseed 138013 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 143 | Harnessimp: rngseed 138014 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Pilfer: envenom cap | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 148 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 156 | Harnessimp: rngseed 138015 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: force beggar kill Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 33 / 33 | same |
| 164 | Harnessimp: rngseed 138016 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Brawler: kick | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 168 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 169 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 173 | Harnessimp: rngseed 138017 | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Brawler: kick | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 178 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 181 | Harnessimp: rngseed 138018 | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Targo: follow Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Brawler: group Targo | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: force beggar kill Targo | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 33 / 33 | same |
| 193 | Harnessimp: rngseed 138019 | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 45 / 45 | same |
| 198 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Targo: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 63 / 63 | same |
| 205 | Harnessimp: rngseed 138020 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 210 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 214 | Harnessimp: rngseed 138021 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 221 | Harnessimp: rngseed 138022 | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Pilfer: trip beggar | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20 / 20 | same |
| 226 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 233 | Harnessimp: rngseed 138023 | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Pilfer: trip | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 238 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 241 | Harnessimp: rngseed 138024 | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Pilfer: hide | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 48 / 48 | same |
| 246 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 310 / 310 | same |
| 251 | Harnessimp: rngseed 138025 | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Pilfer: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 256 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 261 | Harnessimp: rngseed 138026 | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 272 | Harnessimp: rngseed 138027 | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 276 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 65 / 65 | same |
| 277 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 65 / 65 | same |
| 281 | Harnessimp: rngseed 138028 | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25 / 25 | same |
| 292 | Harnessimp: rngseed 138029 | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 296 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 49 / 49 | same |
| 297 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 49 / 49 | same |
| 304 | Harnessimp: rngseed 138030 | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25 / 25 | same |
| 316 | Harnessimp: rngseed 138031 | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 320 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 52 / 52 | same |
| 321 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 52 / 52 | same |
| 325 | Harnessimp: rngseed 138032 | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25 / 25 | same |
| 337 | Harnessimp: rngseed 138033 | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24 / 24 | same |
| 342 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 50 / 50 | same |
| 346 | Harnessimp: rngseed 138034 | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Pilfer: steal gold Targo | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 351 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 355 | Harnessimp: rngseed 138035 | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: set obj box v1 13 | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: set obj box v2 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 361 | Harnessimp: rngseed 138036 | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Pilfer: pick box | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 365 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 366 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23 / 23 | same |
| 370 | Harnessimp: rngseed 138037 | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Pilfer: look Targo | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 375 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 382 | Harnessimp: rngseed 138038 | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: give wand Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Pilfer: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 393 | Harnessimp: rngseed 138039 | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Pilfer: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 51 / 51 | same |
| 398 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Pilfer: remove wand | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Pilfer: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 51 / 51 | same |
| 406 | Harnessimp: rngseed 138040 | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: give figurine Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Pilfer: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23 / 23 | same |
| 417 | Harnessimp: rngseed 138041 | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Pilfer: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 421 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 57 / 57 | same |
| 422 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Pilfer: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Pilfer: drop figurine | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 57 / 57 | same |
| 430 | Harnessimp: rngseed 138042 | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: give scroll Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23 / 23 | same |
| 436 | Harnessimp: rngseed 138043 | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Pilfer: recite scroll cap | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 441 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 446 | Harnessimp: rngseed 138044 | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 104 / 104 | same |
| 451 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 104 / 104 | same |
| 455 | Harnessimp: rngseed 138045 | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10 / 10 | same |
| 463 | Harnessimp: rngseed 138046 | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 106 / 106 | same |
| 468 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: set char Pilfer gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: transfer Pilfer 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 106 / 106 | same |
| 475 | Harnessimp: rngseed 138047 | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Pilfer: list | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 479 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 480 | Harnessimp: rngseed 138048 | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Pilfer: buy bag | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 484 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 485 | Harnessimp: rngseed 138049 | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Pilfer: buy 2*box | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 489 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 490 | Harnessimp: rngseed 138050 | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Pilfer: sell bag | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 494 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 495 | Harnessimp: rngseed 138051 | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Pilfer: value box | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 499 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 500 | Harnessimp: rngseed 138052 | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Pilfer: sell box | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 504 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 506 | Harnessimp: rngseed 140000 | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: advance Pilfer 30 | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: set skill Pilfer all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: advance Brawler 30 | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: set skill Brawler all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: advance Targo 30 | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: set skill Targo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 324 / 324 | same |
| 524 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 324 / 324 | same |
| 528 | Harnessimp: rngseed 140001 | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4 / 4 | same |
| 535 | Harnessimp: rngseed 140002 | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Pilfer: backstab beggar | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 539 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 198 / 198 | same |
| 540 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 198 / 198 | same |
| 544 | Harnessimp: rngseed 140003 | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Pilfer: backstab | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 549 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 552 | Harnessimp: rngseed 140004 | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 104 / 104 | same |
| 559 | Harnessimp: rngseed 140005 | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Brawler: bash beggar | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Brawler: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 563 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 564 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 568 | Harnessimp: rngseed 140006 | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Brawler: bash | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 573 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 576 | Harnessimp: rngseed 140007 | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Brawler: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 580 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 289 / 289 | same |
| 581 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 289 / 289 | same |
| 587 | Harnessimp: rngseed 140008 | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: force beggar kill Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 115 / 115 | same |
| 595 | Harnessimp: rngseed 140009 | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Brawler: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 599 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 198 / 198 | same |
| 600 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 198 / 198 | same |
| 604 | Harnessimp: rngseed 140010 | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 611 | Harnessimp: rngseed 140011 | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Pilfer: dirt beggar | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 615 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 616 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 620 | Harnessimp: rngseed 140012 | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Pilfer: dirt | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 625 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 628 | Harnessimp: rngseed 140013 | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: give small beggar | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: force beggar wield small | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 111 / 111 | same |
| 639 | Harnessimp: rngseed 140014 | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 643 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 226 / 226 | same |
| 644 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 226 / 226 | same |
| 648 | Harnessimp: rngseed 140015 | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 118 / 118 | same |
| 656 | Harnessimp: rngseed 140016 | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 661 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 668 | Harnessimp: rngseed 140017 | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: give bread Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 105 / 105 | same |
| 672 | Harnessimp: rngseed 140018 | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Pilfer: envenom bread | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 676 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 191 / 191 | same |
| 677 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Pilfer: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 191 / 191 | same |
| 682 | Harnessimp: rngseed 140019 | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Pilfer: envenom dagger | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 686 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 299 / 299 | same |
| 687 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 299 / 299 | same |
| 690 | Harnessimp: rngseed 140020 | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 694 | Harnessimp: rngseed 140021 | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Pilfer: envenom cap | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 699 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 704 | Harnessimp: rngseed 140022 | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10 / 10 | same |
| 712 | Harnessimp: rngseed 140023 | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 716 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 717 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 721 | Harnessimp: rngseed 140024 | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 726 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 732 | Harnessimp: rngseed 140025 | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Targo: follow Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Brawler: group Targo | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: force beggar kill Targo | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 119 / 119 | same |
| 744 | Harnessimp: rngseed 140026 | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 748 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 107 / 107 | same |
| 749 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Targo: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 204 / 204 | same |
| 756 | Harnessimp: rngseed 140027 | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 761 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 765 | Harnessimp: rngseed 140028 | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 772 | Harnessimp: rngseed 140029 | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Pilfer: trip beggar | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 776 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 106 / 106 | same |
| 777 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 227 / 227 | same |
| 781 | Harnessimp: rngseed 140030 | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Pilfer: trip | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 786 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 789 | Harnessimp: rngseed 140031 | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Pilfer: hide | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 794 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 341 / 341 | same |
| 802 | Harnessimp: rngseed 140032 | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Pilfer: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 807 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 365 / 365 | same |
| 812 | Harnessimp: rngseed 140033 | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 823 | Harnessimp: rngseed 140034 | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 827 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 209 / 209 | same |
| 828 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 209 / 209 | same |
| 832 | Harnessimp: rngseed 140035 | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 97 / 97 | same |
| 843 | Harnessimp: rngseed 140036 | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 847 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 217 / 217 | same |
| 848 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 217 / 217 | same |
| 852 | Harnessimp: rngseed 140037 | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 110 / 110 | same |
| 864 | Harnessimp: rngseed 140038 | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 868 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 119 / 119 | same |
| 869 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 224 / 224 | same |
| 873 | Harnessimp: rngseed 140039 | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 885 | Harnessimp: rngseed 140040 | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 889 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 206 / 206 | same |
| 890 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 305 / 305 | same |
| 897 | Harnessimp: rngseed 140041 | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Pilfer: steal gold Targo | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 902 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 906 | Harnessimp: rngseed 140042 | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: set obj box v1 13 | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: set obj box v2 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 97 / 97 | same |
| 912 | Harnessimp: rngseed 140043 | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Pilfer: pick box | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 916 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 101 / 101 | same |
| 917 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 101 / 101 | same |
| 921 | Harnessimp: rngseed 140044 | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Pilfer: look Targo | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4 / 4 | same |
| 926 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4 / 4 | same |
| 930 | Harnessimp: rngseed 140045 | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: give wand Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Pilfer: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 941 | Harnessimp: rngseed 140046 | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Pilfer: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 945 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 217 / 217 | same |
| 946 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Pilfer: remove wand | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Pilfer: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 217 / 217 | same |
| 954 | Harnessimp: rngseed 140047 | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: give figurine Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Pilfer: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 965 | Harnessimp: rngseed 140048 | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Pilfer: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 969 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 970 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Pilfer: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Pilfer: drop figurine | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 981 | Harnessimp: rngseed 140049 | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: give scroll Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 987 | Harnessimp: rngseed 140050 | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Pilfer: recite scroll cap | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 992 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 997 | Harnessimp: rngseed 140051 | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 1002 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 1006 | Harnessimp: rngseed 140052 | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13 / 13 | same |
| 1014 | Harnessimp: rngseed 140053 | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Pilfer: wait_out | 4 (prompt) / 4 (prompt) |  | same |
| 1018 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1019 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: set char Pilfer gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: transfer Pilfer 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1026 | Harnessimp: rngseed 140054 | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Pilfer: list | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 1030 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 1031 | Harnessimp: rngseed 140055 | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Pilfer: buy bag | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1035 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1036 | Harnessimp: rngseed 140056 | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Pilfer: buy 2*box | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1040 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1041 | Harnessimp: rngseed 140057 | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Pilfer: sell bag | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 1045 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 1046 | Harnessimp: rngseed 140058 | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Pilfer: value box | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1050 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1051 | Harnessimp: rngseed 140059 | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Pilfer: sell box | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1055 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1057 | Harnessimp: rngseed 142100 | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: advance Pilfer 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: set skill Pilfer all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: advance Brawler 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: set skill Brawler all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: advance Targo 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: set skill Targo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 335 / 335 | same |
| 1075 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 445 / 445 | same |
| 1076 | Harnessimp: rngseed 142101 | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1083 | Harnessimp: rngseed 142102 | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Pilfer: backstab beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1087 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 399 / 399 | same |
| 1088 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 399 / 399 | same |
| 1092 | Harnessimp: rngseed 142103 | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Pilfer: backstab | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1097 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 1103 | Harnessimp: rngseed 142104 | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1110 | Harnessimp: rngseed 142105 | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Brawler: bash beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Brawler: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 54 / 54 | same |
| 1115 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 54 / 54 | same |
| 1119 | Harnessimp: rngseed 142106 | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Brawler: bash | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1124 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 1127 | Harnessimp: rngseed 142107 | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 1131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 32 / 32 | same |
| 1132 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 32 / 32 | same |
| 1135 | Harnessimp: rngseed 142108 | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: force beggar kill Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14 / 14 | same |
| 1143 | Harnessimp: rngseed 142109 | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 29 / 29 | same |
| 1148 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 29 / 29 | same |
| 1152 | Harnessimp: rngseed 142110 | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1159 | Harnessimp: rngseed 142111 | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Pilfer: dirt beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 53 / 53 | same |
| 1164 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 53 / 53 | same |
| 1171 | Harnessimp: rngseed 142112 | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Pilfer: dirt | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1176 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1179 | Harnessimp: rngseed 142113 | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: give small beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: force beggar wield small | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 45 / 45 | same |
| 1190 | Harnessimp: rngseed 142114 | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1194 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 29 / 29 | same |
| 1195 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 60 / 60 | same |
| 1199 | Harnessimp: rngseed 142115 | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14 / 14 | same |
| 1207 | Harnessimp: rngseed 142116 | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 1212 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 63 / 63 | same |
| 1216 | Harnessimp: rngseed 142117 | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: give bread Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1220 | Harnessimp: rngseed 142118 | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Pilfer: envenom bread | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 1224 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 68 / 68 | same |
| 1225 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Pilfer: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 94 / 94 | same |
| 1230 | Harnessimp: rngseed 142119 | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Pilfer: envenom dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1235 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1241 | Harnessimp: rngseed 142120 | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1245 | Harnessimp: rngseed 142121 | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Pilfer: envenom cap | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1250 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1255 | Harnessimp: rngseed 142122 | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 42 / 42 | same |
| 1263 | Harnessimp: rngseed 142123 | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 1267 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 29 / 29 | same |
| 1268 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 29 / 29 | same |
| 1272 | Harnessimp: rngseed 142124 | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1277 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25 / 25 | same |
| 1280 | Harnessimp: rngseed 142125 | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Targo: follow Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Brawler: group Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: force beggar kill Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11 / 11 | same |
| 1292 | Harnessimp: rngseed 142126 | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 1296 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 51 / 51 | same |
| 1297 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Targo: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 76 / 76 | same |
| 1304 | Harnessimp: rngseed 142127 | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1309 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26 / 26 | same |
| 1316 | Harnessimp: rngseed 142128 | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1319 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1323 | Harnessimp: rngseed 142129 | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Pilfer: trip beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 58 / 58 | same |
| 1328 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 58 / 58 | same |
| 1332 | Harnessimp: rngseed 142130 | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Pilfer: trip | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1337 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1340 | Harnessimp: rngseed 142131 | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Pilfer: hide | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1345 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 262 / 262 | same |
| 1350 | Harnessimp: rngseed 142132 | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Pilfer: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1355 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 276 / 276 | same |
| 1360 | Harnessimp: rngseed 142133 | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1365 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1367 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1371 | Harnessimp: rngseed 142134 | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 65 / 65 | same |
| 1376 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 1383 | Harnessimp: rngseed 142135 | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1388 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1392 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1394 | Harnessimp: rngseed 142136 | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1396 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1398 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 53 / 53 | same |
| 1399 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1400 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1402 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 53 / 53 | same |
| 1403 | Harnessimp: rngseed 142137 | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27 / 27 | same |
| 1415 | Harnessimp: rngseed 142138 | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1419 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 55 / 55 | same |
| 1420 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 55 / 55 | same |
| 1424 | Harnessimp: rngseed 142139 | 1 (prompt) / 1 (prompt) |  | same |
| 1425 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1426 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1427 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1428 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1429 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 1436 | Harnessimp: rngseed 142140 | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1440 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 57 / 57 | same |
| 1441 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1443 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1444 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 57 / 57 | same |
| 1445 | Harnessimp: rngseed 142141 | 1 (prompt) / 1 (prompt) |  | same |
| 1446 | Pilfer: steal gold Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1447 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1450 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1451 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1452 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1453 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1454 | Harnessimp: rngseed 142142 | 1 (prompt) / 1 (prompt) |  | same |
| 1455 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 1456 | Harnessimp: set obj box v1 13 | 1 (prompt) / 1 (prompt) |  | same |
| 1457 | Harnessimp: set obj box v2 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 1458 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 1459 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26 / 26 | same |
| 1460 | Harnessimp: rngseed 142143 | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Pilfer: pick box | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 1464 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 1465 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1470 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 1472 | Harnessimp: rngseed 142144 | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Pilfer: look Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1474 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1475 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1476 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1477 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 1481 | Harnessimp: rngseed 142145 | 1 (prompt) / 1 (prompt) |  | same |
| 1482 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Harnessimp: give wand Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | Pilfer: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 1490 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1491 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1492 | Harnessimp: rngseed 142146 | 1 (prompt) / 1 (prompt) |  | same |
| 1493 | Pilfer: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1494 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1496 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 53 / 53 | same |
| 1497 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1499 | Pilfer: remove wand | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Pilfer: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 1502 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1503 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1504 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 79 / 79 | same |
| 1505 | Harnessimp: rngseed 142147 | 1 (prompt) / 1 (prompt) |  | same |
| 1506 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1507 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1508 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1509 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1510 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1511 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 1512 | Harnessimp: give figurine Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1513 | Pilfer: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 1514 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1516 | Harnessimp: rngseed 142148 | 1 (prompt) / 1 (prompt) |  | same |
| 1517 | Pilfer: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 1518 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1519 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1520 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 79 / 79 | same |
| 1521 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1522 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1523 | Pilfer: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 1524 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1525 | Pilfer: drop figurine | 1 (prompt) / 1 (prompt) |  | same |
| 1526 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1527 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1528 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 1529 | Harnessimp: rngseed 142149 | 1 (prompt) / 1 (prompt) |  | same |
| 1530 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 1531 | Harnessimp: give scroll Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1532 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1533 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1534 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1535 | Harnessimp: rngseed 142150 | 1 (prompt) / 1 (prompt) |  | same |
| 1536 | Pilfer: recite scroll cap | 1 (prompt) / 1 (prompt) |  | same |
| 1537 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1538 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1539 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1540 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1541 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 1542 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1543 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1544 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27 / 27 | same |
| 1545 | Harnessimp: rngseed 142151 | 1 (prompt) / 1 (prompt) |  | same |
| 1546 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 1547 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1548 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1549 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1550 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1551 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1552 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1553 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1554 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1555 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1556 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4 / 4 | same |
| 1557 | Harnessimp: rngseed 142152 | 1 (prompt) / 1 (prompt) |  | same |
| 1558 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1559 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1560 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1561 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1562 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1563 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1564 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 130 / 130 | same |
| 1565 | Harnessimp: rngseed 142153 | 1 (prompt) / 1 (prompt) |  | same |
| 1566 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 1567 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1568 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1569 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1570 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1571 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1572 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1573 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1574 | Harnessimp: set char Pilfer gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1575 | Harnessimp: transfer Pilfer 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 1576 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 128 / 128 | same |
| 1577 | Harnessimp: rngseed 142154 | 1 (prompt) / 1 (prompt) |  | same |
| 1578 | Pilfer: list | 1 (prompt) / 1 (prompt) |  | same |
| 1579 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1580 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1581 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1582 | Harnessimp: rngseed 142155 | 1 (prompt) / 1 (prompt) |  | same |
| 1583 | Pilfer: buy bag | 1 (prompt) / 1 (prompt) |  | same |
| 1584 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1585 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1586 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1587 | Harnessimp: rngseed 142156 | 1 (prompt) / 1 (prompt) |  | same |
| 1588 | Pilfer: buy 2*box | 1 (prompt) / 1 (prompt) |  | same |
| 1589 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1590 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1591 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 120 / 120 | same |
| 1592 | Harnessimp: rngseed 142157 | 1 (prompt) / 1 (prompt) |  | same |
| 1593 | Pilfer: sell bag | 1 (prompt) / 1 (prompt) |  | same |
| 1594 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1595 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1596 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1597 | Harnessimp: rngseed 142158 | 1 (prompt) / 1 (prompt) |  | same |
| 1598 | Pilfer: value box | 1 (prompt) / 1 (prompt) |  | same |
| 1599 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1600 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1601 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1602 | Harnessimp: rngseed 142159 | 1 (prompt) / 1 (prompt) |  | same |
| 1603 | Pilfer: sell box | 1 (prompt) / 1 (prompt) |  | same |
| 1604 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1605 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1606 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1607 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 124 / 124 | same |
| 1608 | Harnessimp: rngseed 146000 | 1 (prompt) / 1 (prompt) |  | same |
| 1609 | Harnessimp: set char Pilfer hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1610 | Harnessimp: set char Pilfer mana 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1611 | Harnessimp: set char Pilfer move 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1612 | Harnessimp: restore Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1613 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1614 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1615 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1616 | Harnessimp: set char Brawler hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1617 | Harnessimp: set char Brawler mana 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1618 | Harnessimp: set char Brawler move 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1619 | Harnessimp: restore Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1620 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1621 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1622 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1623 | Harnessimp: set char Targo hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1624 | Harnessimp: set char Targo mana 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1625 | Harnessimp: set char Targo move 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1626 | Harnessimp: restore Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1627 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1628 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1629 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1630 | step 20 | 20 / 20 |  | same |
| 1631 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 241 / 241 | same |
| 1632 | step 20 | 20 / 20 |  | same |
| 1633 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 494 / 494 | same |
| 1634 | step 20 | 20 / 20 |  | same |
| 1635 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 608 / 608 | same |
| 1636 | step 20 | 20 / 20 |  | same |
| 1637 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 726 / 726 | same |
| 1638 | step 20 | 20 / 20 |  | same |
| 1639 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 852 / 852 | same |
| 1640 | step 20 | 20 / 20 |  | same |
| 1641 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1105 / 1105 | same |
| 1642 | step 20 | 20 / 20 |  | same |
| 1643 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1216 / 1216 | same |
| 1644 | step 20 | 20 / 20 |  | same |
| 1645 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1327 / 1327 | same |
| 1646 | step 20 | 20 / 20 |  | same |
| 1647 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1558 / 1558 | same |
| 1648 | step 20 | 20 / 20 |  | same |
| 1649 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1666 / 1666 | same |
| 1650 | step 20 | 20 / 20 |  | same |
| 1651 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1787 / 1787 | same |
| 1652 | step 20 | 20 / 20 |  | same |
| 1653 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2021 / 2021 | same |
| 1654 | Pilfer: score | 1 (prompt) / 1 (prompt) |  | same |
| 1655 | Brawler: score | 1 (prompt) / 1 (prompt) |  | same |
| 1656 | Targo: score | 1 (prompt) / 1 (prompt) |  | same |
| 1657 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Pilfer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Pilfer: stock WILL ECHO after 'Give me a password for Pilfer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Pilfer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer has entered the game.

<<20>>
```

</details>

#### Pilfer

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Pilfer (Y/N)? New character.
Give me a password for Pilfer:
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
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 7: `Pilfer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Brawler`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Brawler: stock WILL ECHO after 'Give me a password for Brawler: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Brawler: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler has entered the game.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler has entered the game.

<<20>>
```

</details>

#### Brawler

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Brawler (Y/N)? New character.
Give me a password for Brawler:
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
Pilfer the Pilferer is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Brawler: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Targo`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Targo: stock WILL ECHO after 'Give me a password for Targo: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Targo: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo has entered the game.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo has entered the game.

<<20>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo has entered the game.

<<20>>
```

</details>

#### Targo

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Targo (Y/N)? New character.
Give me a password for Targo:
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
Brawler the Swordpupil is here.
Pilfer the Pilferer is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Targo: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `Harnessimp: rngseed 137000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 137000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 13: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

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

### Step 15: `Harnessimp: guild Pilfer rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 15.1 (Pilfer): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Pilfer

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;20&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 15.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<20>>␠
```

### Step 16: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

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

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<20>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 17: `Pilfer: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 18: `Harnessimp: transfer Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawler arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler arrives from a puff of smoke.

<<20>>
```

</details>

#### Brawler

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pilfer the Pilferer is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 19: `Brawler: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 20: `Harnessimp: transfer Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Targo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo arrives from a puff of smoke.

<<20>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo arrives from a puff of smoke.

<<20>>
```

</details>

#### Targo

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawler the Swordpupil is here.
Pilfer the Pilferer is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 21: `Targo: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 22: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18, port 18.
RNG trace: 52427 draws in 13977 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 23: `Harnessimp: rngseed 138000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 24: `Harnessimp: advance Pilfer 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 25: `Harnessimp: set skill Pilfer all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 26: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 27: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 28: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 29: `Harnessimp: advance Brawler 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 30: `Harnessimp: set skill Brawler all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 31: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 32: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 33: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 34: `Harnessimp: advance Targo 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 35: `Harnessimp: set skill Targo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 36: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 38: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 39: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 40: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 125, port 125.
RNG trace: 125 draws in 98 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 41: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 125, port 125.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 42: `Harnessimp: rngseed 138001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 43: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 44: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 45: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 47: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 48: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22, port 22.
RNG trace: 22 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 49: `Harnessimp: rngseed 138002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 50: `Pilfer: backstab beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's backstab scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your backstab scratches the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab scratches the beggar.

<<30000>>
```

</details>

### Step 51: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 52: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 53: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20, port 20.
RNG trace: 37 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 54: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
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

### Step 55: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29997/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 56: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 57: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 58: `Harnessimp: rngseed 138003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 59: `Pilfer: backstab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Backstab whom?

<<30000>>
```

</details>

### Step 60: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 61: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 62: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 63: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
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

### Step 64: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 65: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 66: `Harnessimp: rngseed 138004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 68: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 69: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 70: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 71: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 72: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20, port 20.
RNG trace: 20 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 73: `Harnessimp: rngseed 138005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 74: `Brawler: bash beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawler sends the beggar sprawling with a powerful bash.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler sends the beggar sprawling with a powerful bash.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
You slam into the beggar, and send her flying!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler sends the beggar sprawling with a powerful bash.

<<30000>>
```

</details>

### Step 75: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 76: `Brawler: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 77: `Harnessimp: rngstat`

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

### Step 78: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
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

### Step 79: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29990/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 80: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 81: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 41, port 41.
RNG trace: 20 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 82: `Harnessimp: rngseed 138006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 83: `Brawler: bash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 84: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 85: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 86: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 87: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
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

### Step 88: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 89: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 90: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 91: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 92: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 93: `Harnessimp: rngseed 138007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 94: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 95: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 96: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 97: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 98: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 99: `Harnessimp: rngstat`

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

### Step 100: `Harnessimp: rngseed 138008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 101: `Pilfer: dirt beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar is blinded by the dirt in her eyes!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar is blinded by the dirt in her eyes!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar is blinded by the dirt in her eyes!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar is blinded by the dirt in her eyes!

<<30000>>
```

</details>

### Step 102: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 103: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 104: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 36, port 36.
RNG trace: 36 draws in 36 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 105: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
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

### Step 106: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29997/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: -4  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by blind
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.
Spell: 'dirt kicking' modifies hit roll by -4 for 0 hours with bits blind, level 10.

<<20>>
```

</details>

### Step 107: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 108: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 36, port 36.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 109: `Harnessimp: rngseed 138009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 110: `Pilfer: dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't in combat!

<<30000>>
```

</details>

### Step 111: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 112: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 113: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 114: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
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

### Step 115: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 116: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 117: `Harnessimp: rngseed 138010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 118: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

### Step 119: `Harnessimp: give bread Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilfer.

<<30000>>
```

</details>

### Step 120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24, port 24.
RNG trace: 24 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 121: `Harnessimp: rngseed 138011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 122: `Pilfer: envenom bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer treats a bread with deadly poison.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You treat a bread with deadly poison.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer treats a bread with deadly poison.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer treats a bread with deadly poison.

<<30000>>
```

</details>

### Step 123: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 124: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 125: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.
RNG trace: 37 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 126: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 6  Carry weight: 13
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

### Step 127: `Pilfer: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a bread.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a bread.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a bread.

<<30000>>
```

</details>

### Step 128: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 129: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 130: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 131: `Harnessimp: rngseed 138012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 132: `Pilfer: envenom dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer coats a sub issue dagger with deadly venom.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You coat a sub issue dagger with venom.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer coats a sub issue dagger with deadly venom.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer coats a sub issue dagger with deadly venom.

<<30000>>
```

</details>

### Step 133: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 134: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 135: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 56, port 56.
RNG trace: 56 draws in 56 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 136: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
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

### Step 137: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 138: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 56, port 56.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 139: `Harnessimp: rngseed 138013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 140: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 141: `Harnessimp: give cap Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

### Step 142: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 143: `Harnessimp: rngseed 138014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 144: `Pilfer: envenom cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't poison a leather cap.

<<30000>>
```

</details>

### Step 145: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 146: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 147: `Harnessimp: rngstat`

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

### Step 148: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 6  Carry weight: 13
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

### Step 149: `Pilfer: drop cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a leather cap.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

### Step 150: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 151: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 152: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 153: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 154: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 155: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18, port 18.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 156: `Harnessimp: rngseed 138015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 159: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 160: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 162: `Harnessimp: force beggar kill Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating grazes Brawler.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawler.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes you.
The beggar is in excellent condition.

<<29995>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawler.

<<30000>>
```

</details>

### Step 163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 33, port 33.
RNG trace: 33 draws in 29 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 164: `Harnessimp: rngseed 138016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 165: `Brawler: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawler's kick scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler's kick scratches the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
Your kick scratches the beggar.
The beggar has a few scratches.

<<29995>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler's kick scratches the beggar.

<<30000>>
```

</details>

### Step 166: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 167: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29995>>
```

</details>

### Step 168: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21, port 21.
RNG trace: 21 draws in 18 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 169: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 29995/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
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

### Step 170: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29998/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 171: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21, port 21.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 173: `Harnessimp: rngseed 138017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 174: `Brawler: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't fighting anyone.

<<30000>>
```

</details>

### Step 175: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 176: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 177: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 178: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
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

### Step 179: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 180: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 181: `Harnessimp: rngseed 138018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 183: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 184: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 185: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 186: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 187: `Targo: follow Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo now follows you.

<<30000>>
```

</details>

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Brawler.

<<30000>>
```

</details>

### Step 188: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 189: `Brawler: group Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo joins Brawler's group.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo joins Brawler's group.

<<30000>>
```

</details>

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
Targo joins your group.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Brawler's group.

<<30000>>
```

</details>

### Step 190: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 191: `Harnessimp: force beggar kill Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's trip misses Targo.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Targo.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Targo.

<<30000>>
```

</details>

#### Targo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar's trip misses you.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 192: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 33, port 33.
RNG trace: 33 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 193: `Harnessimp: rngseed 138019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 194: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawler rescues Targo!
Brawler's slash injures the beggar.
Brawler's slash grazes the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawler rescues Targo!
Brawler's slash injures the beggar.
Brawler's slash grazes the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (7 lines).

<details><summary>output</summary>

```text
You rescue Targo!
You parry the beggar's attack.
Your slash injures the beggar.
Your slash grazes the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Targo

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawler rescues you!
Brawler's slash injures the beggar.
Brawler's slash grazes the beggar.

<<30000>>
```

</details>

### Step 195: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 196: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 197: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 45, port 45.
RNG trace: 45 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 198: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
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

### Step 199: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29982/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 200: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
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
Master: Brawler  Leader: Brawler  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 201: `Targo: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo stops following you.

<<30000>>
```

</details>

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Brawler.

<<30000>>
```

</details>

### Step 202: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 203: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 204: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 63, port 63.
RNG trace: 18 draws in 18 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 205: `Harnessimp: rngseed 138020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 206: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
That person is not fighting right now.

<<30000>>
```

</details>

### Step 207: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 208: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 209: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 210: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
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

### Step 211: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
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

### Step 212: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 213: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 214: `Harnessimp: rngseed 138021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 216: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 217: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 218: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 219: `Harnessimp: restore beggar`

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

### Step 221: `Harnessimp: rngseed 138022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 222: `Pilfer: trip beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer trips the beggar, sending her to the ground.
Pilfer's trip scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You trip the beggar and the beggar goes down!
Your trip scratches the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer trips the beggar, sending her to the ground.
Pilfer's trip scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer trips the beggar, sending her to the ground.
Pilfer's trip scratches the beggar.

<<30000>>
```

</details>

### Step 223: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 224: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 225: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20, port 20.
RNG trace: 20 draws in 20 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 226: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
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

### Step 227: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29996/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 228: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 229: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 230: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 231: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 232: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.
RNG trace: 17 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 233: `Harnessimp: rngseed 138023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 234: `Pilfer: trip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 235: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 236: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 237: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 238: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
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

### Step 239: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 240: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 241: `Harnessimp: rngseed 138024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138024.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 242: `Pilfer: hide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to hide.

<<30000>>
```

</details>

### Step 243: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 244: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 245: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 48, port 48.
RNG trace: 48 draws in 45 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 246: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 247: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 248: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 249: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 250: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 310, port 310.
RNG trace: 262 draws in 198 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 251: `Harnessimp: rngseed 138025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 252: `Pilfer: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<30000>>
```

</details>

### Step 253: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 254: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 255: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 256: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'sneak' modifies none by 0 for 10 hours with bits sneak, level 10.

<<20>>
```

</details>

### Step 257: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 258: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 259: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 260: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 26 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 261: `Harnessimp: rngseed 138026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 262: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 263: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 264: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 265: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 266: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 267: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 268: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 269: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 270: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 271: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 272: `Harnessimp: rngseed 138027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138027.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 273: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pilfer tried to steal from the beggar.

The beggar's beating scratches Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
Oops.
The beggar's beating scratches you.
The beggar is in excellent condition.

<<29997>>
```

</details>

#### Brawler

Same on both (6 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.

The beggar's beating scratches Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (6 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.

The beggar's beating scratches Pilfer.

<<30000>>
```

</details>

### Step 274: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 275: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29997>>
```

</details>

### Step 276: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 65, port 65.
RNG trace: 65 draws in 63 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 277: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29997/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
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

### Step 278: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 7
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 279: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 280: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 65, port 65.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 281: `Harnessimp: rngseed 138028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 283: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 284: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 285: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 286: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 287: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 288: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 289: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 290: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 291: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25, port 25.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 292: `Harnessimp: rngseed 138029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 293: `Pilfer: steal cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You pocket a leather cap.
Got it!

<<30000>>
```

</details>

### Step 294: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 295: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 296: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 49, port 49.
RNG trace: 49 draws in 49 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 297: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 6  Carry weight: 13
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

### Step 298: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 299: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 300: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 301: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 302: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 303: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 49, port 49.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 304: `Harnessimp: rngseed 138030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 305: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 306: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 307: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 308: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 309: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 310: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 311: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 312: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 313: `Harnessimp: force beggar sleep`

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

### Step 314: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 315: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25, port 25.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 316: `Harnessimp: rngseed 138031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 317: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 25 silver and 11 gold coins.

<<30000>>
```

</details>

### Step 318: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 319: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 320: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 52, port 52.
RNG trace: 52 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 321: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 6  Carry weight: 13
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

### Step 322: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 89  Silver: 225  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 323: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 324: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 52, port 52.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 325: `Harnessimp: rngseed 138032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 326: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 327: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 328: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 329: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 330: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 331: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 332: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 333: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 334: `Harnessimp: force beggar sleep`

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

### Step 335: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 336: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25, port 25.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 337: `Harnessimp: rngseed 138033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138033.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 338: `Pilfer: steal cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You pocket a leather cap.
Got it!

<<30000>>
```

</details>

### Step 339: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 340: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 341: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24, port 24.
RNG trace: 24 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 342: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 7  Carry weight: 14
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

### Step 343: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 344: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 345: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 50, port 50.
RNG trace: 26 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 346: `Harnessimp: rngseed 138034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 347: `Pilfer: steal gold Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't in a clan, leave them alone.

<<30000>>
```

</details>

### Step 348: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 349: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 350: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 351: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 7  Carry weight: 14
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

### Step 352: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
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

### Step 353: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 354: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 355: `Harnessimp: rngseed 138035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 356: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

### Step 357: `Harnessimp: set obj box v1 13`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 358: `Harnessimp: set obj box v2 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 359: `Harnessimp: drop box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a box.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

### Step 360: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 24 draws in 24 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 361: `Harnessimp: rngseed 138036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 362: `Pilfer: pick box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer picks the lock on a box.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You pick the lock on a box.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer picks the lock on a box.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer picks the lock on a box.

<<30000>>
```

</details>

### Step 363: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 364: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 365: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 23 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 366: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 7  Carry weight: 14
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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 368: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 369: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23, port 23.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 370: `Harnessimp: rngseed 138037`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138037.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 371: `Pilfer: look Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer looks at Targo.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
Targo is in excellent condition.

Targo is using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

You peek at the inventory:
     a map of the city of Midgaard

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer looks at Targo.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer looks at you.

<<30000>>
```

</details>

### Step 372: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 373: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 374: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 375: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 7  Carry weight: 14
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

### Step 376: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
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

### Step 377: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 378: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 379: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 380: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 381: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 34 draws in 29 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The poison on a sub issue dagger dries up.

<<30000>>
```

</details>

### Step 382: `Harnessimp: rngseed 138038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138038.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 383: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 384: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 385: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 386: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 387: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 388: `Harnessimp: load obj 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

### Step 389: `Harnessimp: give wand Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a wand of magic missiles to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Pilfer.

<<30000>>
```

</details>

### Step 390: `Pilfer: hold wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer holds a wand of magic missiles in his hand.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a wand of magic missiles in your hand.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a wand of magic missiles in his hand.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a wand of magic missiles in his hand.

<<30000>>
```

</details>

### Step 391: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 392: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 3 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 393: `Harnessimp: rngseed 138039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138039.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 394: `Pilfer: zap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You zap the beggar with a wand of magic missiles.
Your magic missile scratches the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<30000>>
```

</details>

### Step 395: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 396: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 397: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 51, port 51.
RNG trace: 51 draws in 51 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 398: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 8  Carry weight: 15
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

### Step 399: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29996/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 400: `Pilfer: remove wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer stops using a wand of magic missiles.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a wand of magic missiles.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a wand of magic missiles.

<<30000>>
```

</details>

### Step 401: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 402: `Pilfer: drop wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<30000>>
```

</details>

### Step 403: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 404: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 405: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 51, port 51.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 406: `Harnessimp: rngseed 138040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138040.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 407: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 408: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 409: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 410: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 411: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 412: `Harnessimp: load obj 1373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

### Step 413: `Harnessimp: give figurine Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small figurine to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Pilfer.

<<30000>>
```

</details>

### Step 414: `Pilfer: hold figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer holds a small figurine in his hand.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a small figurine in your hand.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a small figurine in his hand.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a small figurine in his hand.

<<30000>>
```

</details>

### Step 415: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 416: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23, port 23.
RNG trace: 23 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 417: `Harnessimp: rngseed 138041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138041.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 418: `Pilfer: brandish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer brandishes a small figurine.
You feel better!

<<20>>
```

</details>

#### Pilfer

Same on both (7 lines).

<details><summary>output</summary>

```text
You brandish a small figurine.
Ok.
Ok.
You feel better!
Ok.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer brandishes a small figurine.
You feel better!

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer brandishes a small figurine.
You feel better!

<<30000>>
```

</details>

### Step 419: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 420: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 421: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 57, port 57.
RNG trace: 57 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 422: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 8  Carry weight: 18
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

### Step 423: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 424: `Pilfer: remove figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer stops using a small figurine.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a small figurine.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a small figurine.

<<30000>>
```

</details>

### Step 425: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 426: `Pilfer: drop figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<30000>>
```

</details>

### Step 427: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 428: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 429: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 57, port 57.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 430: `Harnessimp: rngseed 138042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138042.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 431: `Harnessimp: load obj 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

### Step 432: `Harnessimp: give scroll Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a scroll of identify to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a scroll of identify.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Pilfer.

<<30000>>
```

</details>

### Step 433: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 434: `Harnessimp: give cap Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

### Step 435: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23, port 23.
RNG trace: 23 draws in 23 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 436: `Harnessimp: rngseed 138043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138043.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 437: `Pilfer: recite scroll cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer recites a scroll of identify.

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text
You recite a scroll of identify.
Object 'cap leather' is type armor, extra flags none.
Weight is 1, value is 136, level is 0.
Armor class is 1 pierce, 2 bash, 2 slash, and 0 vs. magic.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer recites a scroll of identify.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer recites a scroll of identify.

<<30000>>
```

</details>

### Step 438: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 439: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 440: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 441: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 8  Carry weight: 15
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

### Step 442: `Pilfer: drop cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a leather cap.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

### Step 443: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 444: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 445: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 446: `Harnessimp: rngseed 138044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138044.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 447: `Pilfer: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer prays for transportation!
Pilfer disappears.

<<20>>
```

</details>

#### Pilfer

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

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

### Step 448: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 449: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 450: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 104, port 104.
RNG trace: 104 draws in 88 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 451: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 7  Carry weight: 14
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

### Step 452: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A leather cap is lying on the ground.
     A small figurine in the shape of a humanoid is standing here.
A beggar is here, asking for a few coins.
Targo the Combatant is here.
Brawler the Combatant is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 453: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 454: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 104, port 104.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 455: `Harnessimp: rngseed 138045`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138045.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 456: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 457: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 458: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 459: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 460: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 461: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 462: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10, port 10.
RNG trace: 10 draws in 10 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 463: `Harnessimp: rngseed 138046`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138046.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 464: `Pilfer: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer prays for transportation!
Pilfer disappears.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text
You recall from combat!  You lose 25 exps.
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

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

### Step 465: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 466: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 467: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 106, port 106.
RNG trace: 106 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 468: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 11  Silver: 25  Exp: 9975
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 7  Carry weight: 14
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

### Step 469: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 470: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A beggar is here, asking for a few coins.
Targo the Combatant is here.
Brawler the Combatant is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 471: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 472: `Harnessimp: set char Pilfer gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 473: `Harnessimp: transfer Pilfer 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The General Store
  You are inside the general store.  All sorts of items are stacked on shelves
behind the counter, safely out of your reach.
A small note hangs on the wall.
A grocer stands at the counter, with a slightly impatient look on his face.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<30000>>
```

</details>

### Step 474: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 106, port 106.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 475: `Harnessimp: rngseed 138047`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138047.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 476: `Pilfer: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (8 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    45 -- ] a box
[ 0    13 -- ] a bag
[ 0    36 -- ] a buffalo water skin
[ 0   112 -- ] a hooded brass lantern
[ 0     6 -- ] a torch

<<30000>>
```

</details>

### Step 477: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 478: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 479: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 100 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 480: `Harnessimp: rngseed 138048`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138048.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 481: `Pilfer: buy bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a bag for 12 silver.

<<30000>>
```

</details>

### Step 482: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 483: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 484: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 485: `Harnessimp: rngseed 138049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138049.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 486: `Pilfer: buy 2*box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a box[2] for 76 silver.

<<30000>>
```

</details>

### Step 487: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 488: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 489: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 490: `Harnessimp: rngseed 138050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138050.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 491: `Pilfer: sell bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a bag for 1 silver and 0 gold piece.

<<30000>>
```

</details>

### Step 492: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 493: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 494: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 495: `Harnessimp: rngseed 138051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138051.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 496: `Pilfer: value box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
The grocer tells you 'I'll give you 6 silver and 0 gold coins for a box'.

<<30000>>
```

</details>

### Step 497: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 498: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 95, port 95.
RNG trace: 95 draws in 80 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 499: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 95, port 95.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 500: `Harnessimp: rngseed 138052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138052.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 501: `Pilfer: sell box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a box for 18 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 502: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 503: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 504: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A beggar is here, asking for a few coins.
Targo the Combatant is here.
Brawler the Combatant is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 505: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 506: `Harnessimp: rngseed 140000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 507: `Harnessimp: advance Pilfer 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<30000>>
```

</details>

### Step 508: `Harnessimp: set skill Pilfer all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 509: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 510: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 511: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 512: `Harnessimp: advance Brawler 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<30000>>
```

</details>

### Step 513: `Harnessimp: set skill Brawler all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 514: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 515: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 516: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 517: `Harnessimp: advance Targo 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<30000>>
```

</details>

### Step 518: `Harnessimp: set skill Targo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 519: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 520: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 521: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 522: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 523: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 324, port 324.
RNG trace: 324 draws in 263 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 524: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 525: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 526: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 527: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 324, port 324.
RNG trace: 94 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 528: `Harnessimp: rngseed 140001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 530: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 531: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 532: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 533: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 534: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4, port 4.
RNG trace: 4 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 535: `Harnessimp: rngseed 140002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 536: `Pilfer: backstab beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's backstab grazes the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your backstab grazes the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab grazes the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab grazes the beggar.

<<30000>>
```

</details>

### Step 537: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 538: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 539: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 198, port 198.
RNG trace: 198 draws in 169 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 540: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 541: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29995/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 542: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 543: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 198, port 198.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 544: `Harnessimp: rngseed 140003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 545: `Pilfer: backstab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Backstab whom?

<<30000>>
```

</details>

### Step 546: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 547: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 548: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 549: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 550: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 551: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 552: `Harnessimp: rngseed 140004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 553: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 554: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 555: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 556: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 557: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 558: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 104, port 104.
RNG trace: 104 draws in 92 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 559: `Harnessimp: rngseed 140005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 560: `Brawler: bash beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawler sends the beggar sprawling with a powerful bash.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler sends the beggar sprawling with a powerful bash.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
You slam into the beggar, and send her flying!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler sends the beggar sprawling with a powerful bash.

<<30000>>
```

</details>

### Step 561: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 562: `Brawler: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 563: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 202, port 202.
RNG trace: 202 draws in 174 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 564: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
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

### Step 565: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29995/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 566: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 567: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 202, port 202.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 568: `Harnessimp: rngseed 140006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 569: `Brawler: bash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 570: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 571: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 572: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 573: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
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

### Step 574: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 575: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 576: `Harnessimp: rngseed 140007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 577: `Brawler: berserk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
Your pulse speeds up, but nothing happens.

<<30000>>
```

</details>

### Step 578: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 579: `Brawler: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 580: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 289, port 289.
RNG trace: 289 draws in 243 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 581: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 29975/30000  Move: 15000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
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

### Step 582: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 583: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 584: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 585: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 586: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 289, port 289.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 587: `Harnessimp: rngseed 140008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 588: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 589: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 590: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 591: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 592: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 593: `Harnessimp: force beggar kill Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 594: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 115, port 115.
RNG trace: 115 draws in 97 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 595: `Harnessimp: rngseed 140009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 596: `Brawler: berserk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
Your pulse speeds up, but nothing happens.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 597: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 598: `Brawler: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 599: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 198, port 198.
RNG trace: 198 draws in 172 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 600: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 29975/30000  Move: 15000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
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

### Step 601: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 602: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 603: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 198, port 198.
RNG trace: 106 draws in 81 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 604: `Harnessimp: rngseed 140010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 606: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 607: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 608: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 609: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 610: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 611: `Harnessimp: rngseed 140011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 612: `Pilfer: dirt beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar is blinded by the dirt in her eyes!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar is blinded by the dirt in her eyes!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar is blinded by the dirt in her eyes!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar is blinded by the dirt in her eyes!

<<30000>>
```

</details>

### Step 613: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 614: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 615: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.
RNG trace: 196 draws in 167 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 616: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 617: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29997/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: -4  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by blind
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.
Spell: 'dirt kicking' modifies hit roll by -4 for 0 hours with bits blind, level 30.

<<20>>
```

</details>

### Step 618: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 619: `Harnessimp: rngstat`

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

### Step 620: `Harnessimp: rngseed 140012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 621: `Pilfer: dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't in combat!

<<30000>>
```

</details>

### Step 622: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 623: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 624: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 625: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 626: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 627: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 628: `Harnessimp: rngseed 140013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 629: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 630: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 631: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 632: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 633: `Harnessimp: load obj 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<30000>>
```

</details>

### Step 634: `Harnessimp: give small beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small sword to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to the beggar.

<<30000>>
```

</details>

### Step 635: `Harnessimp: force beggar wield small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar wields a small sword.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wields a small sword.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wields a small sword.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wields a small sword.

<<30000>>
```

</details>

### Step 636: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 637: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 638: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 111, port 111.
RNG trace: 111 draws in 91 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 639: `Harnessimp: rngseed 140014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 640: `Pilfer: disarm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Pilfer disarms the beggar!
The beggar gets a small sword.
The beggar's trip misses Pilfer.
Pilfer's pierce scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (8 lines).

<details><summary>output</summary>

```text
You disarm the beggar!
The beggar gets a small sword.
You dodge the beggar's attack.
The beggar's trip misses you.
Your pierce scratches the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilfer disarms the beggar!
The beggar gets a small sword.
The beggar's trip misses Pilfer.
Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilfer disarms the beggar!
The beggar gets a small sword.
The beggar's trip misses Pilfer.
Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

### Step 641: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 642: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 643: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 226, port 226.
RNG trace: 226 draws in 184 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 644: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 645: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29999/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 646: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 647: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 226, port 226.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 648: `Harnessimp: rngseed 140015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 649: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 650: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 651: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 652: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 653: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 654: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 655: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 118, port 118.
RNG trace: 118 draws in 101 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 656: `Harnessimp: rngseed 140016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 657: `Pilfer: disarm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your opponent is not wielding a weapon.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 658: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 659: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 660: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 661: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 662: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 663: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 664: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 665: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 666: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 667: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 668: `Harnessimp: rngseed 140017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 669: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

### Step 670: `Harnessimp: give bread Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilfer.

<<30000>>
```

</details>

### Step 671: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 105, port 105.
RNG trace: 105 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 672: `Harnessimp: rngseed 140018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 673: `Pilfer: envenom bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer treats a bread with deadly poison.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You treat a bread with deadly poison.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer treats a bread with deadly poison.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer treats a bread with deadly poison.

<<30000>>
```

</details>

### Step 674: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 675: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 676: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 191, port 191.
RNG trace: 191 draws in 171 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 677: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 8  Carry weight: 56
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

### Step 678: `Pilfer: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a bread.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a bread.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a bread.

<<30000>>
```

</details>

### Step 679: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 680: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 681: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 191, port 191.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 682: `Harnessimp: rngseed 140019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 683: `Pilfer: envenom dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer coats a sub issue dagger with deadly venom.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You coat a sub issue dagger with venom.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer coats a sub issue dagger with deadly venom.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer coats a sub issue dagger with deadly venom.

<<30000>>
```

</details>

### Step 684: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 685: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 686: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 299, port 299.
RNG trace: 299 draws in 255 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 687: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 688: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 689: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 299, port 299.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 690: `Harnessimp: rngseed 140020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 691: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 692: `Harnessimp: give cap Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

### Step 693: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 694: `Harnessimp: rngseed 140021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 695: `Pilfer: envenom cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't poison a leather cap.

<<30000>>
```

</details>

### Step 696: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 697: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 698: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.
RNG trace: 96 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 699: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 8  Carry weight: 56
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

### Step 700: `Pilfer: drop cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a leather cap.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

### Step 701: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 702: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 703: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 704: `Harnessimp: rngseed 140022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 706: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 707: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 708: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 709: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 710: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 711: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10, port 10.
RNG trace: 106 draws in 96 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 712: `Harnessimp: rngseed 140023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 713: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's kick devastates the beggar!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your kick devastates the beggar!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick devastates the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick devastates the beggar!

<<30000>>
```

</details>

### Step 714: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 715: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 716: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 98 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 717: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 718: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29970/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 719: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 720: `Harnessimp: rngstat`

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

### Step 721: `Harnessimp: rngseed 140024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140024.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 722: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't fighting anyone.

<<30000>>
```

</details>

### Step 723: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 724: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 725: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 726: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 727: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 728: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 729: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 730: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 731: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 732: `Harnessimp: rngseed 140025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 734: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 735: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 736: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 737: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 738: `Targo: follow Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo now follows you.

<<30000>>
```

</details>

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Brawler.

<<30000>>
```

</details>

### Step 739: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 740: `Brawler: group Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo joins Brawler's group.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo joins Brawler's group.

<<30000>>
```

</details>

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
Targo joins your group.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Brawler's group.

<<30000>>
```

</details>

### Step 741: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 742: `Harnessimp: force beggar kill Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The beggar trips Targo, sending him to the ground.
The beggar's trip scratches Targo.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Targo, sending him to the ground.
The beggar's trip scratches Targo.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Targo, sending him to the ground.
The beggar's trip scratches Targo.

<<30000>>
```

</details>

#### Targo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar trips you and you go down!
The beggar's trip scratches you.
The beggar is in excellent condition.

<<29997>>
```

</details>

### Step 743: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 119, port 119.
RNG trace: 119 draws in 96 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 744: `Harnessimp: rngseed 140026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 745: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawler rescues Targo!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler rescues Targo!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
You rescue Targo!
The beggar is in excellent condition.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler rescues you!

<<29997>>
```

</details>

### Step 746: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 747: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 748: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 107, port 107.
RNG trace: 107 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 749: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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

### Step 750: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 751: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 29997/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawler  Leader: Brawler  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 752: `Targo: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo stops following you.

<<30000>>
```

</details>

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Brawler.

<<29997>>
```

</details>

### Step 753: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29997>>
```

</details>

### Step 754: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 755: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 204, port 204.
RNG trace: 97 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 756: `Harnessimp: rngseed 140027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140027.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 757: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
That person is not fighting right now.

<<30000>>
```

</details>

### Step 758: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 759: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 760: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 761: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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

### Step 762: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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

### Step 763: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 764: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 765: `Harnessimp: rngseed 140028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 767: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 768: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 769: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 770: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 771: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 102, port 102.
RNG trace: 102 draws in 87 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 772: `Harnessimp: rngseed 140029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 773: `Pilfer: trip beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer trips the beggar, sending her to the ground.
Pilfer's trip grazes the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You trip the beggar and the beggar goes down!
Your trip grazes the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer trips the beggar, sending her to the ground.
Pilfer's trip grazes the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer trips the beggar, sending her to the ground.
Pilfer's trip grazes the beggar.

<<30000>>
```

</details>

### Step 774: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 775: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 776: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 106, port 106.
RNG trace: 106 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 777: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 778: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29994/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 779: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 780: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 227, port 227.
RNG trace: 121 draws in 96 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 781: `Harnessimp: rngseed 140030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 782: `Pilfer: trip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 783: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 784: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 785: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 786: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 787: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 788: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 789: `Harnessimp: rngseed 140031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 790: `Pilfer: hide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to hide.

<<30000>>
```

</details>

### Step 791: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 792: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 793: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 794: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 795: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 796: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 797: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 798: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 799: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 800: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 801: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 341, port 341.
RNG trace: 340 draws in 283 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 802: `Harnessimp: rngseed 140032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 803: `Pilfer: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<30000>>
```

</details>

### Step 804: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 805: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 806: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 807: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 808: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 809: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 810: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 811: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 365, port 365.
RNG trace: 364 draws in 287 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 812: `Harnessimp: rngseed 140033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140033.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 813: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 814: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 815: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 816: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 817: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 818: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 819: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 820: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 821: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 822: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 823: `Harnessimp: rngseed 140034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 824: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer tried to steal from the beggar.


<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
Oops.
You dodge the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.


<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.


<<30000>>
```

</details>

### Step 825: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 826: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 827: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 209, port 209.
RNG trace: 209 draws in 180 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 828: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 829: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 7
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 830: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 831: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 209, port 209.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 832: `Harnessimp: rngseed 140035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 833: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 834: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 835: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 836: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 837: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 838: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 839: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 840: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 841: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 842: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 97, port 97.
RNG trace: 97 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 843: `Harnessimp: rngseed 140036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 844: `Pilfer: steal cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer tried to steal from the beggar.


<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
Oops.
You block the beggar's attack with your shield.
The beggar is in excellent condition.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.


<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.


<<30000>>
```

</details>

### Step 845: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 846: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 847: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 217, port 217.
RNG trace: 217 draws in 188 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 848: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 56  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 7  Carry weight: 55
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

### Step 849: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 7
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 850: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 851: `Harnessimp: rngstat`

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

### Step 852: `Harnessimp: rngseed 140037`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140037.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 853: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 854: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 855: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 856: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 857: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 858: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 859: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 860: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 861: `Harnessimp: force beggar sleep`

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

### Step 862: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 863: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 110, port 110.
RNG trace: 110 draws in 89 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 864: `Harnessimp: rngseed 140038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140038.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 865: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 20 silver and 38 gold coins.

<<30000>>
```

</details>

### Step 866: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 867: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 868: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 119, port 119.
RNG trace: 119 draws in 90 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 869: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 7  Carry weight: 57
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

### Step 870: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 62  Silver: 230  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 871: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 872: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 224, port 224.
RNG trace: 105 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 873: `Harnessimp: rngseed 140039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140039.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 874: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 875: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 876: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 877: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 878: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 879: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 880: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 881: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 882: `Harnessimp: force beggar sleep`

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

### Step 883: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 884: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 885: `Harnessimp: rngseed 140040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140040.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 886: `Pilfer: steal cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You pocket a leather cap.
Got it!

<<30000>>
```

</details>

### Step 887: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 888: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 889: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 206, port 206.
RNG trace: 206 draws in 172 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 890: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 8  Carry weight: 58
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

### Step 891: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 892: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 893: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 894: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 895: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 896: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 305, port 305.
RNG trace: 99 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 897: `Harnessimp: rngseed 140041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140041.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 898: `Pilfer: steal gold Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't in a clan, leave them alone.

<<30000>>
```

</details>

### Step 899: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 900: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 901: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 902: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 8  Carry weight: 58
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

### Step 903: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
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

### Step 904: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 905: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 906: `Harnessimp: rngseed 140042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140042.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 907: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

### Step 908: `Harnessimp: set obj box v1 13`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 909: `Harnessimp: set obj box v2 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 910: `Harnessimp: drop box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a box.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

### Step 911: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 97, port 97.
RNG trace: 97 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 912: `Harnessimp: rngseed 140043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140043.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 913: `Pilfer: pick box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer picks the lock on a box.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You pick the lock on a box.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer picks the lock on a box.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer picks the lock on a box.

<<30000>>
```

</details>

### Step 914: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 915: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 916: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 101, port 101.
RNG trace: 101 draws in 88 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 917: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 8  Carry weight: 58
Age: 17  Played: 0  Last Level: 0  Timer: 1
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

### Step 918: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 919: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 920: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 101, port 101.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 921: `Harnessimp: rngseed 140044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140044.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 922: `Pilfer: look Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer looks at Targo.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
Targo is in excellent condition.

Targo is using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

You peek at the inventory:
     a map of the city of Midgaard

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer looks at Targo.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer looks at you.

<<30000>>
```

</details>

### Step 923: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 924: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 925: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4, port 4.
RNG trace: 4 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 926: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 8  Carry weight: 58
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

### Step 927: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 1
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

### Step 928: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 929: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4, port 4.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 930: `Harnessimp: rngseed 140045`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140045.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 932: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 933: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 934: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 935: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 936: `Harnessimp: load obj 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

### Step 937: `Harnessimp: give wand Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a wand of magic missiles to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Pilfer.

<<30000>>
```

</details>

### Step 938: `Pilfer: hold wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer holds a wand of magic missiles in his hand.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a wand of magic missiles in your hand.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a wand of magic missiles in his hand.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a wand of magic missiles in his hand.

<<30000>>
```

</details>

### Step 939: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 940: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 99, port 99.
RNG trace: 99 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 941: `Harnessimp: rngseed 140046`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140046.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 942: `Pilfer: zap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You zap the beggar with a wand of magic missiles.
Your magic missile scratches the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<30000>>
```

</details>

### Step 943: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 944: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 945: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 217, port 217.
RNG trace: 217 draws in 176 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 946: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 9  Carry weight: 59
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

### Step 947: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29999/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 948: `Pilfer: remove wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer stops using a wand of magic missiles.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a wand of magic missiles.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a wand of magic missiles.

<<30000>>
```

</details>

### Step 949: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 950: `Pilfer: drop wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<30000>>
```

</details>

### Step 951: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 952: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 953: `Harnessimp: rngstat`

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

### Step 954: `Harnessimp: rngseed 140047`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140047.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 956: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 957: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 958: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 959: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 960: `Harnessimp: load obj 1373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

### Step 961: `Harnessimp: give figurine Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small figurine to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Pilfer.

<<30000>>
```

</details>

### Step 962: `Pilfer: hold figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer holds a small figurine in his hand.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a small figurine in your hand.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a small figurine in his hand.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a small figurine in his hand.

<<30000>>
```

</details>

### Step 963: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 964: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 99, port 99.
RNG trace: 99 draws in 87 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 965: `Harnessimp: rngseed 140048`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140048.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 966: `Pilfer: brandish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer brandishes a small figurine.
You feel better!

<<20>>
```

</details>

#### Pilfer

Same on both (7 lines).

<details><summary>output</summary>

```text
You brandish a small figurine.
You feel better!
Ok.
Ok.
Ok.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer brandishes a small figurine.
You feel better!

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer brandishes a small figurine.
You feel better!

<<30000>>
```

</details>

### Step 967: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 968: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 969: `Harnessimp: rngstat`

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

### Step 970: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 9  Carry weight: 62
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

### Step 971: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 972: `Pilfer: remove figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer stops using a small figurine.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a small figurine.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a small figurine.

<<30000>>
```

</details>

### Step 973: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 974: `Pilfer: drop figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<30000>>
```

</details>

### Step 975: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 976: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 977: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 978: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 979: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 980: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 202, port 202.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 981: `Harnessimp: rngseed 140049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140049.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 982: `Harnessimp: load obj 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

### Step 983: `Harnessimp: give scroll Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a scroll of identify to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a scroll of identify.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Pilfer.

<<30000>>
```

</details>

### Step 984: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 985: `Harnessimp: give cap Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

### Step 986: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.
RNG trace: 103 draws in 87 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 987: `Harnessimp: rngseed 140050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140050.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 988: `Pilfer: recite scroll cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer recites a scroll of identify.

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text
You recite a scroll of identify.
Object 'cap leather' is type armor, extra flags none.
Weight is 1, value is 136, level is 0.
Armor class is 1 pierce, 2 bash, 2 slash, and 0 vs. magic.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer recites a scroll of identify.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer recites a scroll of identify.

<<30000>>
```

</details>

### Step 989: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 990: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 991: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 992: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 9  Carry weight: 59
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

### Step 993: `Pilfer: drop cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a leather cap.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

### Step 994: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 995: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 996: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 997: `Harnessimp: rngseed 140051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140051.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 998: `Pilfer: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer prays for transportation!
Pilfer disappears.

<<20>>
```

</details>

#### Pilfer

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

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

### Step 999: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1000: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1001: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 95, port 95.
RNG trace: 95 draws in 81 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1002: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 8  Carry weight: 58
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

### Step 1003: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A leather cap is lying on the ground.
     A small figurine in the shape of a humanoid is standing here.
A beggar is here, asking for a few coins.
Targo the Overlord is here.
Brawler the Overlord is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 1004: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1005: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 95, port 95.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1006: `Harnessimp: rngseed 140052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140052.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1007: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1008: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1009: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1010: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1011: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1012: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating grazes Pilfer.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes you.
The beggar is in excellent condition.

<<29995>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Pilfer.

<<30000>>
```

</details>

### Step 1013: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13, port 13.
RNG trace: 135 draws in 116 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
The beggar dodges your attack.
The beggar is in excellent condition.

<<29995>>
```

</details>

### Step 1014: `Harnessimp: rngseed 140053`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140053.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1015: `Pilfer: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer prays for transportation!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You failed!.
The beggar is in excellent condition.

<<29995>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!

<<30000>>
```

</details>

### Step 1016: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1017: `Pilfer: wait_out`

Passes: stock 4 (prompt), port 4 (prompt) (ran 4).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29995>>
```

</details>

### Step 1018: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1019: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29995/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1037  Silver: 76  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 8  Carry weight: 58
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

### Step 1020: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1021: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pilfer disappears in a mushroom cloud.
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A beggar is here, asking for a few coins.
Targo the Overlord is here.
Brawler the Overlord is here.
Harnessimp the Swordpupil is here.

<<29995>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.
Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.
Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 1022: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1023: `Harnessimp: set char Pilfer gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1024: `Harnessimp: transfer Pilfer 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The General Store
  You are inside the general store.  All sorts of items are stacked on shelves
behind the counter, safely out of your reach.
A small note hangs on the wall.
A grocer stands at the counter, with a slightly impatient look on his face.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<30000>>
```

</details>

### Step 1025: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1026: `Harnessimp: rngseed 140054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140054.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1027: `Pilfer: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (8 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    45 -- ] a box
[ 0    13 -- ] a bag
[ 0    36 -- ] a buffalo water skin
[ 0   112 -- ] a hooded brass lantern
[ 0     6 -- ] a torch

<<30000>>
```

</details>

### Step 1028: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1029: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.
RNG trace: 93 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1030: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1031: `Harnessimp: rngseed 140055`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140055.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1032: `Pilfer: buy bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a bag for 11 silver.

<<30000>>
```

</details>

### Step 1033: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1034: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 3 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1035: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1036: `Harnessimp: rngseed 140056`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140056.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1037: `Pilfer: buy 2*box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a box[2] for 82 silver.

<<30000>>
```

</details>

### Step 1038: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1039: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1040: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1041: `Harnessimp: rngseed 140057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140057.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1042: `Pilfer: sell bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a bag for 2 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 1043: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1044: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 102, port 102.
RNG trace: 102 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1045: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 102, port 102.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1046: `Harnessimp: rngseed 140058`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140058.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1047: `Pilfer: value box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
The grocer tells you 'I'll give you 6 silver and 0 gold coins for a box'.

<<30000>>
```

</details>

### Step 1048: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1049: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1050: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1051: `Harnessimp: rngseed 140059`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140059.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1052: `Pilfer: sell box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a box for 14 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 1053: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1054: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 3 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1055: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A beggar is here, asking for a few coins.
Targo the Overlord is here.
Brawler the Overlord is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 1056: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1057: `Harnessimp: rngseed 142100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142100.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1058: `Harnessimp: advance Pilfer 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 51.

<<30000>>
```

</details>

### Step 1059: `Harnessimp: set skill Pilfer all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1060: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1061: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1062: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1063: `Harnessimp: advance Brawler 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 51.

<<30000>>
```

</details>

### Step 1064: `Harnessimp: set skill Brawler all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1065: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1066: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1067: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1068: `Harnessimp: advance Targo 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 51.

<<30000>>
```

</details>

### Step 1069: `Harnessimp: set skill Targo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1070: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1071: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1072: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1073: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1074: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 335, port 335.
RNG trace: 445 draws in 367 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1075: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 445, port 445.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1076: `Harnessimp: rngseed 142101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142101.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1078: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1079: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1080: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1081: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1082: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1083: `Harnessimp: rngseed 142102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142102.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1084: `Pilfer: backstab beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's backstab injures the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your backstab injures the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab injures the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab injures the beggar.

<<30000>>
```

</details>

### Step 1085: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1086: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1087: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 399, port 399.
RNG trace: 399 draws in 272 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1088: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 8  Carry weight: 57
Age: 17  Played: 0  Last Level: 0  Timer: 1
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

### Step 1089: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1090: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1091: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 399, port 399.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1092: `Harnessimp: rngseed 142103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142103.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1093: `Pilfer: backstab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Backstab whom?

<<30000>>
```

</details>

### Step 1094: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1095: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1096: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1097: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1098: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1099: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1100: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1101: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1102: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28, port 28.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1103: `Harnessimp: rngseed 142104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142104.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1105: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1106: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1107: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1108: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1109: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1110: `Harnessimp: rngseed 142105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142105.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1111: `Brawler: bash beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawler sends the beggar sprawling with a powerful bash.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler sends the beggar sprawling with a powerful bash.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
You slam into the beggar, and send her flying!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler sends the beggar sprawling with a powerful bash.

<<30000>>
```

</details>

### Step 1112: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1113: `Brawler: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1114: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 54, port 54.
RNG trace: 54 draws in 54 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1115: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 1116: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29992/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1117: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1118: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 54, port 54.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1119: `Harnessimp: rngseed 142106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142106.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1120: `Brawler: bash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 1121: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1122: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1123: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1124: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 1125: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1126: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28, port 28.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1127: `Harnessimp: rngseed 142107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142107.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1128: `Brawler: berserk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawler gets a wild look in his eyes.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler gets a wild look in his eyes.

<<30000>>
```

</details>

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
Your pulse races as you are consumed by rage!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler gets a wild look in his eyes.

<<30000>>
```

</details>

### Step 1129: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1130: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1131: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 32, port 32.
RNG trace: 32 draws in 31 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1132: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 29950/30000  Move: 15000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 195  bash: 195  slash: 195  magic: 199
Hit: 12  Dam: 12  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by berserk
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'berserk' modifies armor class by 100 for 5 hours with bits berserk, level 51.
Spell: 'berserk' modifies damage roll by 10 for 5 hours with bits berserk, level 51.
Spell: 'berserk' modifies hit roll by 10 for 5 hours with bits berserk, level 51.

<<20>>
```

</details>

### Step 1133: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 32, port 32.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1135: `Harnessimp: rngseed 142108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142108.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1136: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1137: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1138: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1139: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1140: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1141: `Harnessimp: force beggar kill Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 1142: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14, port 14.
RNG trace: 14 draws in 13 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1143: `Harnessimp: rngseed 142109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142109.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1144: `Brawler: berserk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
You get a little madder.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 1145: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1146: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1147: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 29, port 29.
RNG trace: 29 draws in 29 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1148: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 195  bash: 195  slash: 195  magic: 199
Hit: 12  Dam: 12  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by berserk
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'berserk' modifies armor class by 100 for 5 hours with bits berserk, level 51.
Spell: 'berserk' modifies damage roll by 10 for 5 hours with bits berserk, level 51.
Spell: 'berserk' modifies hit roll by 10 for 5 hours with bits berserk, level 51.

<<20>>
```

</details>

### Step 1149: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1150: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1151: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 29, port 29.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1152: `Harnessimp: rngseed 142110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142110.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1154: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1155: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1156: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1157: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 3 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1159: `Harnessimp: rngseed 142111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142111.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1160: `Pilfer: dirt beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar is blinded by the dirt in her eyes!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar is blinded by the dirt in her eyes!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar is blinded by the dirt in her eyes!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar is blinded by the dirt in her eyes!

<<30000>>
```

</details>

### Step 1161: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1162: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 53, port 53.
RNG trace: 53 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1164: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1165: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29998/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: -4  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by blind
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.
Spell: 'dirt kicking' modifies hit roll by -4 for 0 hours with bits blind, level 51.

<<20>>
```

</details>

### Step 1166: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1167: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1168: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1169: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1170: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 53, port 53.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1171: `Harnessimp: rngseed 142112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142112.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1172: `Pilfer: dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't in combat!

<<30000>>
```

</details>

### Step 1173: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1174: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1175: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1176: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1177: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1178: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1179: `Harnessimp: rngseed 142113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142113.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1181: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1182: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1183: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1184: `Harnessimp: load obj 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<30000>>
```

</details>

### Step 1185: `Harnessimp: give small beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small sword to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to the beggar.

<<30000>>
```

</details>

### Step 1186: `Harnessimp: force beggar wield small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar wields a small sword.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wields a small sword.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wields a small sword.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar wields a small sword.

<<30000>>
```

</details>

### Step 1187: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1188: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 1189: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 45, port 45.
RNG trace: 45 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1190: `Harnessimp: rngseed 142114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142114.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1191: `Pilfer: disarm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer disarms the beggar!
The beggar gets a small sword.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You disarm the beggar!
The beggar gets a small sword.
The beggar is in excellent condition.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer disarms the beggar!
The beggar gets a small sword.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer disarms the beggar!
The beggar gets a small sword.

<<30000>>
```

</details>

### Step 1192: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1193: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1194: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 29, port 29.
RNG trace: 29 draws in 29 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1195: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1196: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1197: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1198: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 60, port 60.
RNG trace: 31 draws in 31 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1199: `Harnessimp: rngseed 142115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142115.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1200: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1201: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1202: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1203: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1204: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1205: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating scratches Pilfer.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
The beggar is in excellent condition.

<<29997>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Pilfer.

<<30000>>
```

</details>

### Step 1206: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14, port 14.
RNG trace: 14 draws in 11 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1207: `Harnessimp: rngseed 142116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142116.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer's pierce scratches the beggar.
Pilfer's pierce scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
Your pierce scratches the beggar.
The beggar dodges your attack.
Your pierce scratches the beggar.
The beggar has a few scratches.

<<29997>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer's pierce scratches the beggar.
Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer's pierce scratches the beggar.
Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

### Step 1208: `Pilfer: disarm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your opponent is not wielding a weapon.
The beggar has a few scratches.

<<29997>>
```

</details>

### Step 1209: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1210: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29997>>
```

</details>

### Step 1211: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.
RNG trace: 63 draws in 60 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1212: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29997/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1213: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29997/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1214: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1215: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 63, port 63.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1216: `Harnessimp: rngseed 142117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142117.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1217: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30000>>
```

</details>

### Step 1218: `Harnessimp: give bread Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilfer.

<<30000>>
```

</details>

### Step 1219: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1220: `Harnessimp: rngseed 142118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142118.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1221: `Pilfer: envenom bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer treats a bread with deadly poison.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You treat a bread with deadly poison.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer treats a bread with deadly poison.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer treats a bread with deadly poison.

<<30000>>
```

</details>

### Step 1222: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1223: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1224: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 68, port 68.
RNG trace: 94 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1225: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 9  Carry weight: 58
Age: 17  Played: 0  Last Level: 0  Timer: 1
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

### Step 1226: `Pilfer: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a bread.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a bread.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a bread.

<<30000>>
```

</details>

### Step 1227: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1228: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 94, port 94.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1230: `Harnessimp: rngseed 142119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142119.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1231: `Pilfer: envenom dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
A sub issue dagger is already envenomed.

<<30000>>
```

</details>

### Step 1232: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1233: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1234: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1235: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1236: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1237: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1238: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1239: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1240: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 26 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1241: `Harnessimp: rngseed 142120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142120.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1242: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 1243: `Harnessimp: give cap Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

### Step 1244: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1245: `Harnessimp: rngseed 142121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142121.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1246: `Pilfer: envenom cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't poison a leather cap.

<<30000>>
```

</details>

### Step 1247: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1248: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1249: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1250: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 9  Carry weight: 58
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

### Step 1251: `Pilfer: drop cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a leather cap.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

### Step 1252: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1253: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1254: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1255: `Harnessimp: rngseed 142122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142122.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1256: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1257: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1258: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1259: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1260: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1261: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 1262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 42, port 42.
RNG trace: 42 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1263: `Harnessimp: rngseed 142123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142123.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1264: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's kick DISEMBOWELS the beggar!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your kick DISEMBOWELS the beggar!
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick DISEMBOWELS the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick DISEMBOWELS the beggar!

<<30000>>
```

</details>

### Step 1265: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1266: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1267: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 29, port 29.
RNG trace: 29 draws in 29 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1268: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1269: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29959/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1270: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1271: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 29, port 29.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1272: `Harnessimp: rngseed 142124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142124.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1273: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't fighting anyone.

<<30000>>
```

</details>

### Step 1274: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1275: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1276: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1277: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1278: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1279: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25, port 25.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1280: `Harnessimp: rngseed 142125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142125.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1281: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1282: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1283: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1284: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1285: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1286: `Targo: follow Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo now follows you.

<<30000>>
```

</details>

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Brawler.

<<30000>>
```

</details>

### Step 1287: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1288: `Brawler: group Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo joins Brawler's group.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo joins Brawler's group.

<<30000>>
```

</details>

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
Targo joins your group.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Brawler's group.

<<30000>>
```

</details>

### Step 1289: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1290: `Harnessimp: force beggar kill Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 1291: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11, port 11.
RNG trace: 11 draws in 10 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1292: `Harnessimp: rngseed 142126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142126.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1293: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawler rescues Targo!
Brawler's slash injures the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawler rescues Targo!
Brawler's slash injures the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (6 lines).

<details><summary>output</summary>

```text
You rescue Targo!
You block the beggar's attack with your shield.
Your slash injures the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawler rescues you!
Brawler's slash injures the beggar.

<<30000>>
```

</details>

### Step 1294: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1295: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1296: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 51, port 51.
RNG trace: 51 draws in 47 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1297: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 195  bash: 195  slash: 195  magic: 199
Hit: 12  Dam: 12  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by berserk
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'berserk' modifies armor class by 100 for 4 hours with bits berserk, level 51.
Spell: 'berserk' modifies damage roll by 10 for 4 hours with bits berserk, level 51.
Spell: 'berserk' modifies hit roll by 10 for 4 hours with bits berserk, level 51.

<<20>>
```

</details>

### Step 1298: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29984/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1299: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawler  Leader: Brawler  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 1300: `Targo: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Targo stops following you.

<<30000>>
```

</details>

#### Targo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Brawler.

<<30000>>
```

</details>

### Step 1301: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1302: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1303: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 76, port 76.
RNG trace: 25 draws in 25 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1304: `Harnessimp: rngseed 142127`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142127.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1305: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
That person is not fighting right now.

<<30000>>
```

</details>

### Step 1306: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1307: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1308: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1309: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 195  bash: 195  slash: 195  magic: 199
Hit: 12  Dam: 12  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by berserk
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'berserk' modifies armor class by 100 for 4 hours with bits berserk, level 51.
Spell: 'berserk' modifies damage roll by 10 for 4 hours with bits berserk, level 51.
Spell: 'berserk' modifies hit roll by 10 for 4 hours with bits berserk, level 51.

<<20>>
```

</details>

### Step 1310: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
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

### Step 1311: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1312: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1313: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1314: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1315: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26, port 26.
RNG trace: 26 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1316: `Harnessimp: rngseed 142128`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142128.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1318: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1319: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1320: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1321: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1322: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1323: `Harnessimp: rngseed 142129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142129.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1324: `Pilfer: trip beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer trips the beggar, sending her to the ground.
Pilfer's trip grazes the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You trip the beggar and the beggar goes down!
Your trip grazes the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer trips the beggar, sending her to the ground.
Pilfer's trip grazes the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer trips the beggar, sending her to the ground.
Pilfer's trip grazes the beggar.

<<30000>>
```

</details>

### Step 1325: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1326: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1327: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 58, port 58.
RNG trace: 58 draws in 58 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1328: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1329: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29994/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1330: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1331: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 58, port 58.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1332: `Harnessimp: rngseed 142130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142130.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1333: `Pilfer: trip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 1334: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1335: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1336: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1337: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1338: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1339: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 27 draws in 27 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1340: `Harnessimp: rngseed 142131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142131.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1341: `Pilfer: hide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to hide.

<<30000>>
```

</details>

### Step 1342: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1343: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1344: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1345: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1346: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 1347: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1348: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1349: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 262, port 262.
RNG trace: 261 draws in 200 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1350: `Harnessimp: rngseed 142132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142132.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1351: `Pilfer: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<30000>>
```

</details>

### Step 1352: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1353: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1354: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1355: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1356: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 1357: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1358: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 276, port 276.
RNG trace: 275 draws in 228 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1360: `Harnessimp: rngseed 142133`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142133.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1362: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1363: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1364: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1365: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 1366: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 1367: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1368: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1369: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1370: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 3 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1371: `Harnessimp: rngseed 142134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142134.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1372: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pilfer tried to steal from the beggar.

The beggar's beating scratches Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
Oops.
The beggar's beating scratches you.
The beggar is in excellent condition.

<<29997>>
```

</details>

#### Brawler

Same on both (6 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.

The beggar's beating scratches Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (6 lines).

<details><summary>output</summary>

```text

Pilfer tried to steal from the beggar.

The beggar's beating scratches Pilfer.

<<30000>>
```

</details>

### Step 1373: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1374: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29997>>
```

</details>

### Step 1375: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 65, port 65.
RNG trace: 65 draws in 65 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1376: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29997/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 8  Carry weight: 57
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

### Step 1377: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 7
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1378: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1379: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1380: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1381: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1382: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 102, port 102.
RNG trace: 37 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1383: `Harnessimp: rngseed 142135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142135.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1385: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1386: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1387: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1388: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 1389: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 1390: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1391: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1392: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1393: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 3 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1394: `Harnessimp: rngseed 142136`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142136.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1395: `Pilfer: steal cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You pocket a leather cap.
Got it!

<<30000>>
```

</details>

### Step 1396: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1397: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1398: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 53, port 53.
RNG trace: 53 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1399: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 999  Silver: 99  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 9  Carry weight: 58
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

### Step 1400: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1401: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1402: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 53, port 53.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1403: `Harnessimp: rngseed 142137`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142137.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1404: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1405: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1406: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1407: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1408: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 1409: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 1410: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1411: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1412: `Harnessimp: force beggar sleep`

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

### Step 1413: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1414: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27, port 27.
RNG trace: 27 draws in 27 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1415: `Harnessimp: rngseed 142138`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142138.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1416: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 95 silver and 75 gold coins.

<<30000>>
```

</details>

### Step 1417: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1418: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1419: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 55, port 55.
RNG trace: 55 draws in 55 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1420: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 9  Carry weight: 62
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

### Step 1421: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 25  Silver: 155  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1422: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1423: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 55, port 55.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1424: `Harnessimp: rngseed 142139`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142139.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1426: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1427: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1428: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1429: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 1430: `Harnessimp: give cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to the beggar.

<<30000>>
```

</details>

### Step 1431: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1432: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1433: `Harnessimp: force beggar sleep`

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<30000>>
```

</details>

### Step 1434: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1435: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28, port 28.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1436: `Harnessimp: rngseed 142140`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142140.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1437: `Pilfer: steal cap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You pocket a leather cap.
Got it!

<<30000>>
```

</details>

### Step 1438: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1439: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1440: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 57, port 57.
RNG trace: 57 draws in 57 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1441: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 10  Carry weight: 63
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

### Step 1442: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 100  Silver: 250  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1443: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1444: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 57, port 57.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1445: `Harnessimp: rngseed 142141`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142141.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1446: `Pilfer: steal gold Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't in a clan, leave them alone.

<<30000>>
```

</details>

### Step 1447: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1448: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1449: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1450: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 10  Carry weight: 63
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

### Step 1451: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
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

### Step 1452: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1453: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1454: `Harnessimp: rngseed 142142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142142.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1455: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30000>>
```

</details>

### Step 1456: `Harnessimp: set obj box v1 13`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1457: `Harnessimp: set obj box v2 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1458: `Harnessimp: drop box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a box.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<30000>>
```

</details>

### Step 1459: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26, port 26.
RNG trace: 26 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1460: `Harnessimp: rngseed 142143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142143.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1461: `Pilfer: pick box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer picks the lock on a box.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You pick the lock on a box.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer picks the lock on a box.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer picks the lock on a box.

<<30000>>
```

</details>

### Step 1462: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1463: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1464: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28, port 28.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1465: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 10  Carry weight: 63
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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1467: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1468: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1469: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1470: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1471: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28, port 28.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1472: `Harnessimp: rngseed 142144`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142144.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1473: `Pilfer: look Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer looks at Targo.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
Targo is in excellent condition.

Targo is using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

You peek at the inventory:
     a map of the city of Midgaard

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer looks at Targo.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer looks at you.

<<30000>>
```

</details>

### Step 1474: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1475: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1476: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 28 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1477: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 10  Carry weight: 63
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

### Step 1478: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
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

### Step 1479: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1480: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28, port 28.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1481: `Harnessimp: rngseed 142145`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142145.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1483: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1484: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1485: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1486: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1487: `Harnessimp: load obj 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<30000>>
```

</details>

### Step 1488: `Harnessimp: give wand Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a wand of magic missiles to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Pilfer.

<<30000>>
```

</details>

### Step 1489: `Pilfer: hold wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer holds a wand of magic missiles in his hand.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a wand of magic missiles in your hand.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a wand of magic missiles in his hand.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a wand of magic missiles in his hand.

<<30000>>
```

</details>

### Step 1490: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1491: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1492: `Harnessimp: rngseed 142146`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142146.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1493: `Pilfer: zap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You zap the beggar with a wand of magic missiles.
Your magic missile scratches the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile scratches the beggar.

<<30000>>
```

</details>

### Step 1494: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1495: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1496: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 53, port 53.
RNG trace: 53 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1497: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 11  Carry weight: 64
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

### Step 1498: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29996/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1499: `Pilfer: remove wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer stops using a wand of magic missiles.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a wand of magic missiles.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a wand of magic missiles.

<<30000>>
```

</details>

### Step 1500: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1501: `Pilfer: drop wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wand of magic missiles.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a wand of magic missiles.

<<30000>>
```

</details>

### Step 1502: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1503: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1504: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 79, port 79.
RNG trace: 26 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1505: `Harnessimp: rngseed 142147`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142147.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1507: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1508: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1509: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1510: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1511: `Harnessimp: load obj 1373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<30000>>
```

</details>

### Step 1512: `Harnessimp: give figurine Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small figurine to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Pilfer.

<<30000>>
```

</details>

### Step 1513: `Pilfer: hold figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer holds a small figurine in his hand.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a small figurine in your hand.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a small figurine in his hand.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer holds a small figurine in his hand.

<<30000>>
```

</details>

### Step 1514: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1515: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1516: `Harnessimp: rngseed 142148`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142148.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1517: `Pilfer: brandish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer brandishes a small figurine.
You feel better!

<<20>>
```

</details>

#### Pilfer

Same on both (8 lines).

<details><summary>output</summary>

```text
You brandish a small figurine.
You feel better!
Ok.
Ok.
Ok.
The poison on a sub issue dagger dries up.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer brandishes a small figurine.
You feel better!

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer brandishes a small figurine.
You feel better!

<<30000>>
```

</details>

### Step 1518: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1519: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1520: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 79, port 79.
RNG trace: 79 draws in 65 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1521: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 37  Hunger: 37  Full: 26  Drunk: 0
Carry number: 11  Carry weight: 67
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

### Step 1522: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1523: `Pilfer: remove figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer stops using a small figurine.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a small figurine.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer stops using a small figurine.

<<30000>>
```

</details>

### Step 1524: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1525: `Pilfer: drop figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small figurine.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a small figurine.

<<30000>>
```

</details>

### Step 1526: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1527: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1528: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.
RNG trace: 24 draws in 24 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1529: `Harnessimp: rngseed 142149`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142149.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1530: `Harnessimp: load obj 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<30000>>
```

</details>

### Step 1531: `Harnessimp: give scroll Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a scroll of identify to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a scroll of identify.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Pilfer.

<<30000>>
```

</details>

### Step 1532: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<30000>>
```

</details>

### Step 1533: `Harnessimp: give cap Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilfer.

<<30000>>
```

</details>

### Step 1534: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1535: `Harnessimp: rngseed 142150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142150.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1536: `Pilfer: recite scroll cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer recites a scroll of identify.

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text
You recite a scroll of identify.
Object 'cap leather' is type armor, extra flags none.
Weight is 1, value is 136, level is 0.
Armor class is 1 pierce, 2 bash, 2 slash, and 0 vs. magic.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer recites a scroll of identify.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer recites a scroll of identify.

<<30000>>
```

</details>

### Step 1537: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1538: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1539: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1540: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 37  Hunger: 37  Full: 26  Drunk: 0
Carry number: 11  Carry weight: 64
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

### Step 1541: `Pilfer: drop cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer drops a leather cap.

<<20>>
```

</details>

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather cap.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer drops a leather cap.

<<30000>>
```

</details>

### Step 1542: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1543: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1544: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27, port 27.
RNG trace: 26 draws in 26 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1545: `Harnessimp: rngseed 142151`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142151.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1546: `Pilfer: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer prays for transportation!
Pilfer disappears.

<<20>>
```

</details>

#### Pilfer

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

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

### Step 1547: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1548: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1549: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1550: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 37  Hunger: 37  Full: 26  Drunk: 0
Carry number: 10  Carry weight: 63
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

### Step 1551: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A leather cap is lying on the ground.
     A small figurine in the shape of a humanoid is standing here.
A beggar is here, asking for a few coins.
Targo the Knight Hero is here.
Brawler the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 1552: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1553: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1554: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1555: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1556: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4, port 4.
RNG trace: 4 draws in 4 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1557: `Harnessimp: rngseed 142152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142152.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30000>>
```

</details>

### Step 1559: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30000>>
```

</details>

### Step 1560: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1561: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1562: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1563: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar is in excellent condition.

<<30000>>
```

</details>

### Step 1564: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 130, port 130.
RNG trace: 130 draws in 114 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1565: `Harnessimp: rngseed 142153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142153.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1566: `Pilfer: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer prays for transportation!
Pilfer disappears.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text
You recall from combat!  You lose 25 exps.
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

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer prays for transportation!
Pilfer disappears.

<<30000>>
```

</details>

### Step 1567: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1568: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1569: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1570: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1074  Silver: 194  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 37  Hunger: 37  Full: 26  Drunk: 0
Carry number: 10  Carry weight: 63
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

### Step 1571: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 51  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: dodge kick_dirt trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 1572: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A beggar is here, asking for a few coins.
Targo the Knight Hero is here.
Brawler the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 1573: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<30000>>
```

</details>

### Step 1574: `Harnessimp: set char Pilfer gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1575: `Harnessimp: transfer Pilfer 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The General Store
  You are inside the general store.  All sorts of items are stacked on shelves
behind the counter, safely out of your reach.
A small note hangs on the wall.
A grocer stands at the counter, with a slightly impatient look on his face.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disappears in a mushroom cloud.

<<30000>>
```

</details>

### Step 1576: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 128, port 128.
RNG trace: 127 draws in 112 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1577: `Harnessimp: rngseed 142154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142154.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1578: `Pilfer: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (8 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    45 -- ] a box
[ 0    13 -- ] a bag
[ 0    36 -- ] a buffalo water skin
[ 0   112 -- ] a hooded brass lantern
[ 0     6 -- ] a torch

<<30000>>
```

</details>

### Step 1579: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1580: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1581: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1582: `Harnessimp: rngseed 142155`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142155.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1583: `Pilfer: buy bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a bag for 11 silver.

<<30000>>
```

</details>

### Step 1584: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1585: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1586: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1587: `Harnessimp: rngseed 142156`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142156.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1588: `Pilfer: buy 2*box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a box[2] for 68 silver.

<<30000>>
```

</details>

### Step 1589: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1590: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 120 draws in 102 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1591: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 120, port 120.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1592: `Harnessimp: rngseed 142157`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142157.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1593: `Pilfer: sell bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a bag for 1 silver and 0 gold piece.

<<30000>>
```

</details>

### Step 1594: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1595: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 3 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1596: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1597: `Harnessimp: rngseed 142158`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142158.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1598: `Pilfer: value box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
The grocer tells you 'I'll give you 6 silver and 0 gold coins for a box'.

<<30000>>
```

</details>

### Step 1599: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1600: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1601: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1602: `Harnessimp: rngseed 142159`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142159.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1603: `Pilfer: sell box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a box for 19 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 1604: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1605: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 2 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1606: `Harnessimp: transfer Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A beggar is here, asking for a few coins.
Targo the Knight Hero is here.
Brawler the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer arrives from a puff of smoke.

<<30000>>
```

</details>

### Step 1607: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 124, port 124.
RNG trace: 122 draws in 103 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1608: `Harnessimp: rngseed 146000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 146000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1609: `Harnessimp: set char Pilfer hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1610: `Harnessimp: set char Pilfer mana 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1611: `Harnessimp: set char Pilfer move 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1612: `Harnessimp: restore Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<1000>>
```

</details>

### Step 1613: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1614: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1615: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1616: `Harnessimp: set char Brawler hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1617: `Harnessimp: set char Brawler mana 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1618: `Harnessimp: set char Brawler move 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1619: `Harnessimp: restore Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<1000>>
```

</details>

### Step 1620: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1621: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1622: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1623: `Harnessimp: set char Targo hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1624: `Harnessimp: set char Targo mana 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1625: `Harnessimp: set char Targo move 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1626: `Harnessimp: restore Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<1000>>
```

</details>

### Step 1627: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1628: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1629: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1630: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1631: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 241, port 241.
RNG trace: 241 draws in 208 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1632: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1633: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 494, port 494.
RNG trace: 253 draws in 212 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1634: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1635: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 608, port 608.
RNG trace: 114 draws in 104 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1636: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1637: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 726, port 726.
RNG trace: 118 draws in 104 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1638: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1639: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 852, port 852.
RNG trace: 267 draws in 227 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1640: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1641: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1105, port 1105.
RNG trace: 112 draws in 98 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1642: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1643: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1216, port 1216.
RNG trace: 111 draws in 98 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1644: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1645: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1327, port 1327.
RNG trace: 111 draws in 103 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1646: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1647: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1558, port 1558.
RNG trace: 231 draws in 202 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1648: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1649: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1666, port 1666.
RNG trace: 108 draws in 102 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1650: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1651: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1787, port 1787.
RNG trace: 121 draws in 107 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1652: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1653: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2021, port 2021.
RNG trace: 234 draws in 206 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1654: `Pilfer: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Pilfer the Assassin Hero, level 51, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 1011/30000 hit, 1005/30000 mana, 1051/30000 movement.
You have 55 practices and 53 training sessions.
You are carrying 10/102 items with weight 61/257 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
You have scored 51000 exp, and have 1000 gold and 135 silver coins.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Hitroll: 1  Damroll: 0.
Alignment: 0.  You are neutral.

<<1011>>
```

</details>

### Step 1655: `Brawler: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Brawler the Knight Hero, level 51, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 1016/30000 hit, 1006/30000 mana, 1051/30000 movement.
You have 55 practices and 53 training sessions.
You are carrying 5/96 items with weight 14/292 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 51000 exp, and have 0 gold and 0 silver coins.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 195  bash: 195  slash: 195  magic: 199
You are hopelessly vulnerable to piercing.
You are hopelessly vulnerable to bashing.
You are hopelessly vulnerable to slashing.
You are hopelessly vulnerable to magic.
Hitroll: 12  Damroll: 12.
Alignment: 0.  You are neutral.

<<1016>>
```

</details>

### Step 1656: `Targo: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Targo the Knight Hero, level 51, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 1019/30000 hit, 1004/30000 mana, 1051/30000 movement.
You have 55 practices and 53 training sessions.
You are carrying 5/96 items with weight 14/292 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 51000 exp, and have 0 gold and 0 silver coins.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Hitroll: 2  Damroll: 2.
Alignment: 0.  You are neutral.

<<1019>>
```

</details>

### Step 1657: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 453 draws in 408 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
