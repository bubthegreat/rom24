# Differential run: `skills`

| | |
|---|---|
| Scenario | `skills` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 4c7439a |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 2 allowed |
| Lagged steps | 255, 1070 |
| Telnet differs | 1, 4, 6, 8, 10 |
| Steps | 1450, 2849 passes |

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
| 22 | Harnessimp: rngseed 138000 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: advance Pilfer 10 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: set skill Pilfer all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: advance Brawler 10 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: set skill Brawler all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: advance Targo 10 | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: set skill Targo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 122 / 122 | same |
| 40 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: rngseed 138001 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Pilfer: backstab beggar | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 49 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23 / 23 | same |
| 50 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: rngseed 138002 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Pilfer: backstab | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16 / 16 | same |
| 58 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: rngseed 138003 | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Brawler: bash beggar | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Brawler: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 69 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 38 / 38 | same |
| 70 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: rngseed 138004 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Brawler: bash | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 78 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: rngseed 138005 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Pilfer: dirt beggar | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 92 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 41 / 41 | same |
| 93 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: rngseed 138006 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Pilfer: dirt | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 101 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: give bread Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: rngseed 138007 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Pilfer: envenom bread | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 41 / 41 | same |
| 110 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Pilfer: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: rngseed 138008 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Pilfer: envenom dagger | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 53 / 53 | same |
| 119 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: rngseed 138009 | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Pilfer: envenom cap | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 128 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: rngseed 138010 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: force beggar kill Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10 / 10 | same |
| 143 | Harnessimp: rngseed 138011 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Brawler: kick | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20 / 20 | same |
| 148 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: rngseed 138012 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Brawler: kick | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 156 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Targo: follow Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Brawler: group Targo | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: force beggar kill Targo | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: rngseed 138013 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 173 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Targo: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: rngseed 138014 | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 184 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: rngseed 138015 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Pilfer: trip beggar | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 196 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20 / 20 | same |
| 197 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: rngseed 138016 | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Pilfer: trip | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 208 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: rngseed 138017 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Pilfer: hide | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20 / 20 | same |
| 215 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: rngseed 138018 | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Pilfer: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 224 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: rngseed 138019 | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Pilfer: wait_out | 5 (prompt) / 5 (prompt) |  | same |
| 241 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 59 / 59 | same |
| 242 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: rngseed 138020 | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Pilfer: steal cap beggar | 5 (prompt) / 5 (prompt) |  | lagged |
| 256 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Pilfer: wait_out | 25 (prompt) / 25 (prompt) |  | same |
| 258 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 52 / 52 | same |
| 259 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: rngseed 138021 | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 48 / 48 | same |
| 280 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: rngseed 138022 | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 46 / 46 | same |
| 298 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: rngseed 138023 | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Pilfer: steal gold Targo | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 306 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: set obj box v1 13 | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: set obj box v2 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: rngseed 138024 | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Pilfer: pick box | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 317 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 318 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: rngseed 138025 | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Pilfer: look Targo | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 326 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: give wand Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Pilfer: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: rngseed 138026 | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Pilfer: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 49 / 49 | same |
| 346 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Pilfer: remove wand | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Pilfer: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: give figurine Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Pilfer: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: rngseed 138027 | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Pilfer: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 366 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 68 / 68 | same |
| 367 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Pilfer: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Pilfer: drop figurine | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: give scroll Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: rngseed 138028 | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Pilfer: recite scroll cap | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24 / 24 | same |
| 383 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: rngseed 138029 | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 392 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: rngseed 138030 | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14 / 14 | same |
| 403 | Harnessimp: rngseed 138031 | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Pilfer: wait_out | 4 (prompt) / 4 (prompt) |  | same |
| 407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 408 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: set char Pilfer gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: transfer Pilfer 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: rngseed 138032 | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Pilfer: list | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 418 | Harnessimp: rngseed 138033 | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Pilfer: buy bag | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 422 | Harnessimp: rngseed 138034 | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Pilfer: buy 2*box | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 426 | Harnessimp: rngseed 138035 | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Pilfer: sell bag | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 91 / 91 | same |
| 430 | Harnessimp: rngseed 138036 | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Pilfer: value box | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 434 | Harnessimp: rngseed 138037 | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Pilfer: sell box | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 438 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: rngseed 140000 | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: advance Pilfer 30 | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: set skill Pilfer all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: advance Brawler 30 | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: set skill Brawler all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: advance Targo 30 | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: set skill Targo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 324 / 324 | same |
| 457 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: rngseed 140001 | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Pilfer: backstab beggar | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 469 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 216 / 216 | same |
| 470 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: rngseed 140002 | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Pilfer: backstab | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 478 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: rngseed 140003 | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Brawler: bash beggar | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Brawler: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 489 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 490 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: rngseed 140004 | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Brawler: bash | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 498 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: rngseed 140005 | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 504 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 97 / 97 | same |
| 505 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: rngseed 140006 | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: force beggar kill Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12 / 12 | same |
| 518 | Harnessimp: rngseed 140007 | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 523 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: rngseed 140008 | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Pilfer: dirt beggar | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 535 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 97 / 97 | same |
| 536 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: rngseed 140009 | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Pilfer: dirt | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 544 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: give small beggar | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: force beggar wield small | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: rngseed 140010 | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 117 / 117 | same |
| 557 | Harnessimp: rngseed 140011 | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 561 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 562 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: rngseed 140012 | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12 / 12 | same |
| 573 | Harnessimp: rngseed 140013 | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 578 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: give bread Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: rngseed 140014 | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Pilfer: envenom bread | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 590 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 205 / 205 | same |
| 591 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Pilfer: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: rngseed 140015 | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Pilfer: envenom dagger | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 599 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 201 / 201 | same |
| 600 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: rngseed 140016 | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Pilfer: envenom cap | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 609 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: rngseed 140017 | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12 / 12 | same |
| 621 | Harnessimp: rngseed 140018 | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 625 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 626 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: rngseed 140019 | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 634 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Targo: follow Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Brawler: group Targo | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: force beggar kill Targo | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: rngseed 140020 | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 653 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 654 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Targo: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: rngseed 140021 | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 665 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: rngseed 140022 | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Pilfer: trip beggar | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 677 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 194 / 194 | same |
| 678 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: rngseed 140023 | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Pilfer: trip | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 686 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: rngseed 140024 | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Pilfer: hide | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 693 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: rngseed 140025 | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Pilfer: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 705 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: rngseed 140026 | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 722 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 204 / 204 | same |
| 723 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: rngseed 140027 | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 739 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 206 / 206 | same |
| 740 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: rngseed 140028 | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 757 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 758 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: rngseed 140029 | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 775 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 221 / 221 | same |
| 776 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: rngseed 140030 | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Pilfer: steal gold Targo | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 787 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: set obj box v1 13 | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: set obj box v2 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: rngseed 140031 | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Pilfer: pick box | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 798 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 799 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: rngseed 140032 | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Pilfer: look Targo | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 807 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: give wand Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Pilfer: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: rngseed 140033 | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Pilfer: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 823 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 213 / 213 | same |
| 824 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Pilfer: remove wand | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Pilfer: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: give figurine Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Pilfer: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: rngseed 140034 | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Pilfer: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 844 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 206 / 206 | same |
| 845 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Pilfer: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Pilfer: drop figurine | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: give scroll Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: rngseed 140035 | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Pilfer: recite scroll cap | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 864 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: rngseed 140036 | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 873 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: rngseed 140037 | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10 / 10 | same |
| 884 | Harnessimp: rngseed 140038 | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Pilfer: wait_out | 4 (prompt) / 4 (prompt) |  | same |
| 888 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 889 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: set char Pilfer gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: transfer Pilfer 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: rngseed 140039 | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Pilfer: list | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 899 | Harnessimp: rngseed 140040 | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Pilfer: buy bag | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 903 | Harnessimp: rngseed 140041 | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Pilfer: buy 2*box | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 108 / 108 | same |
| 907 | Harnessimp: rngseed 140042 | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Pilfer: sell bag | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 911 | Harnessimp: rngseed 140043 | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Pilfer: value box | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 915 | Harnessimp: rngseed 140044 | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Pilfer: sell box | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5 / 5 | same |
| 919 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: rngseed 142100 | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: advance Pilfer 51 | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: set skill Pilfer all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: advance Brawler 51 | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: set skill Brawler all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: advance Targo 51 | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: set skill Targo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 453 / 453 | same |
| 938 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: rngseed 142101 | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Pilfer: backstab beggar | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 947 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 216 / 216 | same |
| 948 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: rngseed 142102 | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Pilfer: backstab | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 956 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: rngseed 142103 | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Brawler: bash beggar | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Brawler: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 970 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 111 / 111 | same |
| 971 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: rngseed 142104 | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Brawler: bash | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 979 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: rngseed 142105 | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 985 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 115 / 115 | same |
| 986 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: rngseed 142106 | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: force beggar kill Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 996 | Harnessimp: rngseed 142107 | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Brawler: berserk | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1001 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: rngseed 142108 | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Pilfer: dirt beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1013 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 111 / 111 | same |
| 1014 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: rngseed 142109 | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Pilfer: dirt | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1025 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Harnessimp: give small beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: force beggar wield small | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: rngseed 142110 | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 36 / 36 | same |
| 1038 | Harnessimp: rngseed 142111 | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1042 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 195 / 195 | same |
| 1043 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: rngseed 142112 | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11 / 11 | same |
| 1054 | Harnessimp: rngseed 142113 | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Pilfer: disarm | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 100 / 100 | same |
| 1059 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: give bread Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: rngseed 142114 | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Pilfer: envenom bread | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Pilfer: wait_out | 7 (prompt) / 7 (prompt) |  | same |
| 1068 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 301 / 301 | same |
| 1069 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Pilfer: drop bread | 27 (prompt) / 27 (prompt) |  | lagged |
| 1071 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: rngseed 142115 | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Pilfer: envenom dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Pilfer: wait_out | 36 (prompt) / 36 (prompt) |  | same |
| 1077 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 86 / 86 | same |
| 1078 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: rngseed 142116 | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Pilfer: envenom cap | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26 / 26 | same |
| 1090 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: rngseed 142117 | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8 / 8 | same |
| 1102 | Harnessimp: rngseed 142118 | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 1106 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 51 / 51 | same |
| 1107 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: rngseed 142119 | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Pilfer: kick | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1115 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Targo: follow Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Brawler: group Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: force beggar kill Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: rngseed 142120 | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Brawler: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 1131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 60 / 60 | same |
| 1132 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Targo: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: rngseed 142121 | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Brawler: rescue Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1143 | Harnessimp: stat char Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: rngseed 142122 | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Pilfer: trip beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 58 / 58 | same |
| 1159 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: rngseed 142123 | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Pilfer: trip | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1167 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: rngseed 142124 | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Pilfer: hide | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26 / 26 | same |
| 1174 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: rngseed 142125 | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Pilfer: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1183 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Pilfer: visible | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: rngseed 142126 | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1200 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 70 / 70 | same |
| 1201 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: rngseed 142127 | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1220 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 70 / 70 | same |
| 1221 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: rngseed 142128 | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Pilfer: steal gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1238 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 60 / 60 | same |
| 1239 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: give cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: set char beggar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: set char beggar silver 250 | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: rngseed 142129 | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Pilfer: steal cap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1256 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 57 / 57 | same |
| 1257 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: rngseed 142130 | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Pilfer: steal gold Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1265 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: set obj box v1 13 | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: set obj box v2 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: rngseed 142131 | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Pilfer: pick box | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Pilfer: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 1276 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27 / 27 | same |
| 1277 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: rngseed 142132 | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Pilfer: look Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1288 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: stat char Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: give wand Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Pilfer: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: rngseed 142133 | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Pilfer: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1304 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 58 / 58 | same |
| 1305 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Pilfer: remove wand | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Pilfer: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: give figurine Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1319 | Pilfer: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: rngseed 142134 | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Pilfer: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Pilfer: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 1325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 64 / 64 | same |
| 1326 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Pilfer: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Pilfer: drop figurine | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: give scroll Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: give cap Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: rngseed 142135 | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Pilfer: recite scroll cap | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27 / 27 | same |
| 1342 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Pilfer: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Harnessimp: rngseed 142136 | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1351 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Brawler: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Targo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Harnessimp: set char beggar level 51 | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: rngseed 142137 | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: force beggar kill Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10 / 10 | same |
| 1365 | Harnessimp: rngseed 142138 | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Pilfer: recall | 1 (prompt) / 1 (prompt) |  | same |
| 1367 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Pilfer: wait_out | 4 (prompt) / 4 (prompt) |  | same |
| 1369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1370 | Harnessimp: stat char Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: set char Pilfer gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: transfer Pilfer 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: rngseed 142139 | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Pilfer: list | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1380 | Harnessimp: rngseed 142140 | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Pilfer: buy bag | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 1384 | Harnessimp: rngseed 142141 | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Pilfer: buy 2*box | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 118 / 118 | same |
| 1388 | Harnessimp: rngseed 142142 | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Pilfer: sell bag | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 1392 | Harnessimp: rngseed 142143 | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Pilfer: value box | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1396 | Harnessimp: rngseed 142144 | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Pilfer: sell box | 1 (prompt) / 1 (prompt) |  | same |
| 1398 | Pilfer: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 1400 | Harnessimp: transfer Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: rngseed 146000 | 1 (prompt) / 1 (prompt) |  | same |
| 1402 | Harnessimp: set char Pilfer hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: set char Pilfer mana 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Harnessimp: set char Pilfer move 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Harnessimp: restore Pilfer | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: set char Pilfer hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: set char Pilfer mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: set char Pilfer move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: set char Brawler hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Harnessimp: set char Brawler mana 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: set char Brawler move 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: restore Brawler | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: set char Brawler hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: set char Brawler mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1415 | Harnessimp: set char Brawler move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Harnessimp: set char Targo hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: set char Targo mana 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Harnessimp: set char Targo move 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Harnessimp: restore Targo | 1 (prompt) / 1 (prompt) |  | same |
| 1420 | Harnessimp: set char Targo hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: set char Targo mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: set char Targo move 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | step 20 | 20 / 20 |  | same |
| 1424 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 376 / 376 | same |
| 1425 | step 20 | 20 / 20 |  | same |
| 1426 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 503 / 503 | same |
| 1427 | step 20 | 20 / 20 |  | same |
| 1428 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 740 / 740 | same |
| 1429 | step 20 | 20 / 20 |  | same |
| 1430 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 861 / 861 | same |
| 1431 | step 20 | 20 / 20 |  | same |
| 1432 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 988 / 988 | same |
| 1433 | step 20 | 20 / 20 |  | same |
| 1434 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1242 / 1242 | same |
| 1435 | step 20 | 20 / 20 |  | same |
| 1436 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1372 / 1372 | same |
| 1437 | step 20 | 20 / 20 |  | same |
| 1438 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1489 / 1489 | same |
| 1439 | step 20 | 20 / 20 |  | same |
| 1440 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1713 / 1713 | same |
| 1441 | step 20 | 20 / 20 |  | same |
| 1442 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1826 / 1826 | same |
| 1443 | step 20 | 20 / 20 |  | same |
| 1444 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1936 / 1936 | same |
| 1445 | step 20 | 20 / 20 |  | same |
| 1446 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2170 / 2170 | same |
| 1447 | Pilfer: score | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Brawler: score | 1 (prompt) / 1 (prompt) |  | same |
| 1449 | Targo: score | 1 (prompt) / 1 (prompt) |  | same |
| 1450 | final drain | 60 / 60 |  | same |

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

### Step 22: `Harnessimp: rngseed 138000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 23: `Harnessimp: advance Pilfer 10`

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

### Step 24: `Harnessimp: set skill Pilfer all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 25: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 26: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 27: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 28: `Harnessimp: advance Brawler 10`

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

### Step 29: `Harnessimp: set skill Brawler all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 30: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 31: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 32: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 33: `Harnessimp: advance Targo 10`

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

### Step 34: `Harnessimp: set skill Targo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 35: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 36: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 38: `Harnessimp: restore room`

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

### Step 39: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 122, port 122.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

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

### Step 41: `Harnessimp: load mob 3065`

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

### Step 42: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 43: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 44: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 45: `Harnessimp: rngseed 138001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Pilfer: backstab beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's backstab hits the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your backstab hits the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab hits the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's backstab hits the beggar.

<<30000>>
```

</details>

### Step 47: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 48: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 49: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23, port 23.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 50: `Harnessimp: stat char Pilfer`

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

### Step 51: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29988/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 52: `Harnessimp: restore room`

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

### Step 53: `Harnessimp: rngseed 138002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 54: `Pilfer: backstab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Backstab whom?

<<30000>>
```

</details>

### Step 55: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 56: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 57: `Harnessimp: rngstat`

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

### Step 58: `Harnessimp: stat char Pilfer`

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

### Step 59: `Harnessimp: restore room`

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

### Step 61: `Harnessimp: load mob 3065`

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

### Step 62: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 63: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 64: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 65: `Harnessimp: rngseed 138003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 66: `Brawler: bash beggar`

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

### Step 67: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 68: `Brawler: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 69: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 38, port 38.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 70: `Harnessimp: stat char Brawler`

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

### Step 71: `Harnessimp: stat char beggar`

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

### Step 72: `Harnessimp: restore room`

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

### Step 73: `Harnessimp: rngseed 138004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 74: `Brawler: bash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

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

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 77: `Harnessimp: rngstat`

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

### Step 79: `Harnessimp: restore room`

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

### Step 80: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 81: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 82: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 84: `Harnessimp: load mob 3065`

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

### Step 85: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 86: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 87: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 88: `Harnessimp: rngseed 138005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 89: `Pilfer: dirt beggar`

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

### Step 90: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 91: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 92: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 41, port 41.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 93: `Harnessimp: stat char Pilfer`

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

### Step 94: `Harnessimp: stat char beggar`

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

### Step 95: `Harnessimp: restore room`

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

### Step 96: `Harnessimp: rngseed 138006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 97: `Pilfer: dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't in combat!

<<30000>>
```

</details>

### Step 98: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 99: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 100: `Harnessimp: rngstat`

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

### Step 101: `Harnessimp: stat char Pilfer`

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

### Step 102: `Harnessimp: restore room`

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

### Step 103: `Harnessimp: load obj 3011`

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

### Step 104: `Harnessimp: give bread Pilfer`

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

### Step 105: `Harnessimp: rngseed 138007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 106: `Pilfer: envenom bread`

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

### Step 107: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 108: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 109: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 41, port 41.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 110: `Harnessimp: stat char Pilfer`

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

### Step 111: `Pilfer: drop bread`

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

### Step 112: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 113: `Harnessimp: restore room`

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

### Step 114: `Harnessimp: rngseed 138008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 115: `Pilfer: envenom dagger`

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

### Step 116: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 117: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 118: `Harnessimp: rngstat`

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

### Step 119: `Harnessimp: stat char Pilfer`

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

### Step 120: `Harnessimp: restore room`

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

### Step 121: `Harnessimp: load obj 3061`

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

### Step 122: `Harnessimp: give cap Pilfer`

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

### Step 123: `Harnessimp: rngseed 138009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 124: `Pilfer: envenom cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't poison a leather cap.

<<30000>>
```

</details>

### Step 125: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 126: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 127: `Harnessimp: rngstat`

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

### Step 128: `Harnessimp: stat char Pilfer`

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

### Step 129: `Pilfer: drop cap`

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

### Step 130: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 131: `Harnessimp: restore room`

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

### Step 132: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 133: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 134: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 136: `Harnessimp: load mob 3065`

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

### Step 137: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 138: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 139: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 140: `Harnessimp: rngseed 138010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 141: `Harnessimp: force beggar kill Brawler`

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

### Step 142: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10, port 10.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 143: `Harnessimp: rngseed 138011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 144: `Brawler: kick`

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

<<30000>>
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

### Step 146: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 147: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20, port 20.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 148: `Harnessimp: stat char Brawler`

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

### Step 149: `Harnessimp: stat char beggar`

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

### Step 150: `Harnessimp: restore room`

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

### Step 151: `Harnessimp: rngseed 138012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 152: `Brawler: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't fighting anyone.

<<30000>>
```

</details>

### Step 153: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 154: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 155: `Harnessimp: rngstat`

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

### Step 156: `Harnessimp: stat char Brawler`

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

### Step 157: `Harnessimp: restore room`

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

### Step 158: `Harnessimp: purge`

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

### Step 159: `Harnessimp: load mob 3065`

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

### Step 160: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 162: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 163: `Targo: follow Brawler`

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

### Step 164: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 165: `Brawler: group Targo`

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

### Step 166: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 167: `Harnessimp: force beggar kill Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating scratches Targo.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Targo.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Targo.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
The beggar is in excellent condition.

<<29996>>
```

</details>

### Step 168: `Harnessimp: rngseed 138013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 169: `Brawler: rescue Targo`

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

<<29996>>
```

</details>

### Step 170: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 171: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18, port 18.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 173: `Harnessimp: stat char Brawler`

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

### Step 174: `Harnessimp: stat char beggar`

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

### Step 175: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 29996/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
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

### Step 176: `Targo: follow self`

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

<<29996>>
```

</details>

### Step 177: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29996>>
```

</details>

### Step 178: `Harnessimp: restore room`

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

### Step 179: `Harnessimp: rngseed 138014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 180: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
That person is not fighting right now.

<<30000>>
```

</details>

### Step 181: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 182: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 183: `Harnessimp: rngstat`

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

### Step 184: `Harnessimp: stat char Brawler`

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

### Step 185: `Harnessimp: stat char Targo`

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

### Step 186: `Harnessimp: restore room`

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

### Step 188: `Harnessimp: load mob 3065`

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

### Step 189: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 190: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 191: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 192: `Harnessimp: rngseed 138015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 193: `Pilfer: trip beggar`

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

### Step 194: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 195: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 196: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20, port 20.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 197: `Harnessimp: stat char Pilfer`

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

### Step 198: `Harnessimp: stat char beggar`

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

### Step 199: `Harnessimp: restore room`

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

### Step 200: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 201: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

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

### Step 203: `Harnessimp: rngseed 138016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 204: `Pilfer: trip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 205: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 206: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 207: `Harnessimp: rngstat`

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

### Step 208: `Harnessimp: stat char Pilfer`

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

### Step 209: `Harnessimp: restore room`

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

### Step 210: `Harnessimp: rngseed 138017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 211: `Pilfer: hide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to hide.

<<30000>>
```

</details>

### Step 212: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 213: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 214: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20, port 20.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 215: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 216: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 217: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 218: `Harnessimp: restore room`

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

### Step 219: `Harnessimp: rngseed 138018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Pilfer: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<30000>>
```

</details>

### Step 221: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 222: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 223: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 224: `Harnessimp: stat char Pilfer`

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
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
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

### Step 225: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 226: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 227: `Harnessimp: restore room`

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

### Step 228: `Harnessimp: purge`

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

### Step 229: `Harnessimp: load mob 3065`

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

### Step 230: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 231: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 232: `Harnessimp: load obj 3061`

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

### Step 233: `Harnessimp: give cap beggar`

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

### Step 234: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 235: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 236: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 237: `Harnessimp: rngseed 138019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 238: `Pilfer: steal gold beggar`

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

### Step 239: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 240: `Pilfer: wait_out`

Passes: stock 5 (prompt), port 5 (prompt) (ran 5).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The poison on a sub issue dagger dries up.

<<30000>>
```

</details>

### Step 241: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 59, port 59.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 242: `Harnessimp: stat char Pilfer`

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
Carry number: 5  Carry weight: 12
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

### Step 243: `Harnessimp: stat char beggar`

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

### Step 244: `Harnessimp: restore room`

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

### Step 245: `Harnessimp: purge`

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

### Step 246: `Harnessimp: load mob 3065`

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

### Step 247: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 248: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 249: `Harnessimp: load obj 3061`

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

### Step 250: `Harnessimp: give cap beggar`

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

### Step 251: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 252: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 253: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 254: `Harnessimp: rngseed 138020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 255: `Pilfer: steal cap beggar`

Passes: stock 5 (prompt), port 5 (prompt) (ran 5).

**lagged**: a prompt came after pass 1. The command waited on a wait state or behind an earlier line, so this step may hold other output, and a reply may land in a later step.

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 256: `Harnessimp: peace`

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
You pocket a leather cap.
Got it!

<<30000>>
```

</details>

### Step 257: `Pilfer: wait_out`

Passes: stock 25 (prompt), port 25 (prompt) (ran 25).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 258: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 52, port 52.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 259: `Harnessimp: stat char Pilfer`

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

### Step 260: `Harnessimp: stat char beggar`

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

### Step 261: `Harnessimp: restore room`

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

### Step 262: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 263: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 264: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 266: `Harnessimp: load mob 3065`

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

### Step 267: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 268: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 269: `Harnessimp: load obj 3061`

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

### Step 270: `Harnessimp: give cap beggar`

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

### Step 271: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 272: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 273: `Harnessimp: force beggar sleep`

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

### Step 274: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 275: `Harnessimp: rngseed 138021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 276: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 33 silver and 1 gold coins.

<<30000>>
```

</details>

### Step 277: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 278: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 279: `Harnessimp: rngstat`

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

### Step 280: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 281: `Harnessimp: stat char beggar`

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
Lv: 10  Class: mobile  Align: 400  Gold: 99  Silver: 217  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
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

### Step 282: `Harnessimp: restore room`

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

### Step 283: `Harnessimp: purge`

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

### Step 284: `Harnessimp: load mob 3065`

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

### Step 285: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 286: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 287: `Harnessimp: load obj 3061`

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

### Step 288: `Harnessimp: give cap beggar`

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

### Step 289: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 290: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 291: `Harnessimp: force beggar sleep`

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

### Step 292: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 293: `Harnessimp: rngseed 138022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 294: `Pilfer: steal cap beggar`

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

### Step 295: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 296: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 297: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 46, port 46.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 298: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 299: `Harnessimp: stat char beggar`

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

### Step 300: `Harnessimp: restore room`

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

### Step 301: `Harnessimp: rngseed 138023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 302: `Pilfer: steal gold Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't in a clan, leave them alone.

<<30000>>
```

</details>

### Step 303: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 304: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 305: `Harnessimp: rngstat`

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

### Step 306: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 307: `Harnessimp: stat char Targo`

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

### Step 308: `Harnessimp: restore room`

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

### Step 309: `Harnessimp: load obj 3033`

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

### Step 310: `Harnessimp: set obj box v1 13`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 311: `Harnessimp: set obj box v2 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 312: `Harnessimp: drop box`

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

### Step 313: `Harnessimp: rngseed 138024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138024.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 314: `Pilfer: pick box`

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

### Step 315: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 316: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 317: `Harnessimp: rngstat`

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

### Step 318: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 320: `Harnessimp: restore room`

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

### Step 321: `Harnessimp: rngseed 138025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 322: `Pilfer: look Targo`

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

### Step 323: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 324: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 325: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 326: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 327: `Harnessimp: stat char Targo`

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

### Step 328: `Harnessimp: restore room`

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

### Step 329: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 330: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 331: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 333: `Harnessimp: load mob 3065`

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

### Step 334: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 335: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 336: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 337: `Harnessimp: load obj 3044`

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

### Step 338: `Harnessimp: give wand Pilfer`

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

### Step 339: `Pilfer: hold wand`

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

### Step 340: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 341: `Harnessimp: rngseed 138026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 342: `Pilfer: zap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile hits the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text
You zap the beggar with a wand of magic missiles.
Your magic missile hits the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile hits the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilfer zaps the beggar with a wand of magic missiles.
Pilfer's magic missile hits the beggar.

<<30000>>
```

</details>

### Step 343: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 344: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 345: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 49, port 49.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 346: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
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

### Step 347: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29991/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 348: `Pilfer: remove wand`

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

### Step 349: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 350: `Pilfer: drop wand`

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

### Step 351: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 352: `Harnessimp: restore room`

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

### Step 354: `Harnessimp: load mob 3065`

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

### Step 355: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 356: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 357: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 358: `Harnessimp: load obj 1373`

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

### Step 359: `Harnessimp: give figurine Pilfer`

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

### Step 360: `Pilfer: hold figurine`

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

### Step 361: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 362: `Harnessimp: rngseed 138027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138027.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 363: `Pilfer: brandish`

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

### Step 364: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 365: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 366: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 68, port 68.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 367: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 8  Carry weight: 18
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

### Step 368: `Harnessimp: stat char beggar`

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

### Step 369: `Pilfer: remove figurine`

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

### Step 370: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 371: `Pilfer: drop figurine`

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

### Step 372: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 373: `Harnessimp: restore room`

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

### Step 374: `Harnessimp: load obj 3040`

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

### Step 375: `Harnessimp: give scroll Pilfer`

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

### Step 376: `Harnessimp: load obj 3061`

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

### Step 377: `Harnessimp: give cap Pilfer`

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

### Step 378: `Harnessimp: rngseed 138028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 379: `Pilfer: recite scroll cap`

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

### Step 381: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 382: `Harnessimp: rngstat`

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

### Step 383: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 384: `Pilfer: drop cap`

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

### Step 385: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 386: `Harnessimp: restore room`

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

### Step 387: `Harnessimp: rngseed 138029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 388: `Pilfer: recall`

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

### Step 389: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 390: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 391: `Harnessimp: rngstat`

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

### Step 392: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 393: `Harnessimp: transfer Pilfer`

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

### Step 394: `Harnessimp: restore room`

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

### Step 395: `Harnessimp: purge`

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

### Step 396: `Harnessimp: load mob 3065`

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

### Step 397: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 398: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 399: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 400: `Harnessimp: rngseed 138030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 401: `Harnessimp: force beggar kill Pilfer`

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

<<29998>>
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

### Step 402: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14, port 14.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 403: `Harnessimp: rngseed 138031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 404: `Pilfer: recall`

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

<<29998>>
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

### Step 405: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 406: `Pilfer: wait_out`

Passes: stock 4 (prompt), port 4 (prompt) (ran 4).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29998>>
```

</details>

### Step 407: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 408: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29998/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 1  Silver: 33  Exp: 10000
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

### Step 409: `Harnessimp: stat char beggar`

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

### Step 410: `Harnessimp: transfer Pilfer`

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
Targo the Combatant is here.
Brawler the Combatant is here.
Harnessimp the Swordpupil is here.

<<29998>>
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

### Step 411: `Harnessimp: restore room`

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

### Step 412: `Harnessimp: set char Pilfer gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 413: `Harnessimp: transfer Pilfer 3010`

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

### Step 414: `Harnessimp: rngseed 138032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 415: `Pilfer: list`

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

### Step 416: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 417: `Harnessimp: rngstat`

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

### Step 418: `Harnessimp: rngseed 138033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138033.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 419: `Pilfer: buy bag`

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

### Step 420: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 421: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 422: `Harnessimp: rngseed 138034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 423: `Pilfer: buy 2*box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a box[2] for 84 silver.

<<30000>>
```

</details>

### Step 424: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 425: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 426: `Harnessimp: rngseed 138035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 427: `Pilfer: sell bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a bag for 4 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 428: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 429: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 91, port 91.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 430: `Harnessimp: rngseed 138036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 431: `Pilfer: value box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
The grocer tells you 'I'll give you 6 silver and 0 gold coins for a box'.

<<30000>>
```

</details>

### Step 432: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 433: `Harnessimp: rngstat`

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

### Step 434: `Harnessimp: rngseed 138037`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 138037.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 435: `Pilfer: sell box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a box for 16 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 436: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 437: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 438: `Harnessimp: transfer Pilfer`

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

### Step 439: `Harnessimp: rngseed 140000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 440: `Harnessimp: advance Pilfer 30`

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

### Step 441: `Harnessimp: set skill Pilfer all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 442: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 443: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 444: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 445: `Harnessimp: advance Brawler 30`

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

### Step 446: `Harnessimp: set skill Brawler all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 447: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 448: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 449: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 450: `Harnessimp: advance Targo 30`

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

### Step 451: `Harnessimp: set skill Targo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 452: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 453: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 454: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 455: `Harnessimp: restore room`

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

### Step 456: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 324, port 324.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 457: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 458: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 459: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 460: `Harnessimp: purge`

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

### Step 461: `Harnessimp: load mob 3065`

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

### Step 462: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 463: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 464: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 465: `Harnessimp: rngseed 140001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 466: `Pilfer: backstab beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Pilfer's backstab hits the beggar.
The beggar's beating scratches Pilfer.
Pilfer's pierce scratches the beggar.
Pilfer's pierce scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (7 lines).

<details><summary>output</summary>

```text
Your backstab hits the beggar.
The beggar's beating scratches you.
Your pierce scratches the beggar.
Your pierce scratches the beggar.
The beggar has a few scratches.

<<29999>>
```

</details>

#### Brawler

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilfer's backstab hits the beggar.
The beggar's beating scratches Pilfer.
Pilfer's pierce scratches the beggar.
Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilfer's backstab hits the beggar.
The beggar's beating scratches Pilfer.
Pilfer's pierce scratches the beggar.
Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

### Step 467: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 468: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29999>>
```

</details>

### Step 469: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 216, port 216.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 470: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29999/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 471: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29986/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 472: `Harnessimp: restore room`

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

### Step 473: `Harnessimp: rngseed 140002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 474: `Pilfer: backstab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Backstab whom?

<<30000>>
```

</details>

### Step 475: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 476: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 477: `Harnessimp: rngstat`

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

### Step 478: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 479: `Harnessimp: restore room`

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

### Step 480: `Harnessimp: purge`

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

### Step 481: `Harnessimp: load mob 3065`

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

### Step 482: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 483: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 484: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 485: `Harnessimp: rngseed 140003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 486: `Brawler: bash beggar`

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

### Step 487: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 488: `Brawler: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 489: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 490: `Harnessimp: stat char Brawler`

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
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 491: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29993/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 492: `Harnessimp: restore room`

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

### Step 493: `Harnessimp: rngseed 140004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 494: `Brawler: bash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 495: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 496: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 497: `Harnessimp: rngstat`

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

### Step 498: `Harnessimp: stat char Brawler`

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
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 499: `Harnessimp: restore room`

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

### Step 500: `Harnessimp: rngseed 140005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 501: `Brawler: berserk`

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

### Step 502: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 503: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 504: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 97, port 97.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 505: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 29950/30000  Move: 15000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 155  bash: 155  slash: 155  magic: 159
Hit: 8  Dam: 8  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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
Spell: 'berserk' modifies armor class by 60 for 3 hours with bits berserk, level 30.
Spell: 'berserk' modifies damage roll by 6 for 3 hours with bits berserk, level 30.
Spell: 'berserk' modifies hit roll by 6 for 3 hours with bits berserk, level 30.

<<20>>
```

</details>

### Step 506: `Harnessimp: restore room`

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

### Step 507: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 508: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 509: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 510: `Harnessimp: purge`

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

### Step 511: `Harnessimp: load mob 3065`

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

### Step 512: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 513: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 514: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 515: `Harnessimp: rngseed 140006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 516: `Harnessimp: force beggar kill Brawler`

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

### Step 517: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12, port 12.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The beggar's beating scratches Brawler.
Brawler's slash injures the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawler.
Brawler's slash injures the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
Your slash injures the beggar.
The beggar dodges your attack.
The beggar has a few scratches.

<<29998>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawler.
Brawler's slash injures the beggar.

<<30000>>
```

</details>

### Step 518: `Harnessimp: rngseed 140007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 519: `Brawler: berserk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
You get a little madder.
The beggar has a few scratches.

<<29998>>
```

</details>

### Step 520: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 521: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29998>>
```

</details>

### Step 522: `Harnessimp: rngstat`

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

### Step 523: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 29998/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 155  bash: 155  slash: 155  magic: 159
Hit: 8  Dam: 8  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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
Spell: 'berserk' modifies armor class by 60 for 3 hours with bits berserk, level 30.
Spell: 'berserk' modifies damage roll by 6 for 3 hours with bits berserk, level 30.
Spell: 'berserk' modifies hit roll by 6 for 3 hours with bits berserk, level 30.

<<20>>
```

</details>

### Step 524: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29986/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 525: `Harnessimp: restore room`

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

### Step 526: `Harnessimp: purge`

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

### Step 527: `Harnessimp: load mob 3065`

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

### Step 528: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 529: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 530: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 531: `Harnessimp: rngseed 140008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 532: `Pilfer: dirt beggar`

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

### Step 533: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 534: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 535: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 97, port 97.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 536: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 537: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29996/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 538: `Harnessimp: restore room`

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

### Step 539: `Harnessimp: rngseed 140009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 540: `Pilfer: dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't in combat!

<<30000>>
```

</details>

### Step 541: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 542: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 543: `Harnessimp: rngstat`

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

### Step 544: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 545: `Harnessimp: restore room`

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

### Step 547: `Harnessimp: load mob 3065`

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

### Step 548: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 549: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 550: `Harnessimp: load obj 3021`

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

### Step 551: `Harnessimp: give small beggar`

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

### Step 552: `Harnessimp: force beggar wield small`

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

### Step 553: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 554: `Harnessimp: rngseed 140010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 555: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The beggar's slice scratches Pilfer.
The beggar trips Pilfer, sending him to the ground.
The beggar's trip scratches Pilfer.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's slice scratches you.
The beggar trips you and you go down!
The beggar's trip scratches you.
The beggar is in excellent condition.

<<29992>>
```

</details>

#### Brawler

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's slice scratches Pilfer.
The beggar trips Pilfer, sending him to the ground.
The beggar's trip scratches Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's slice scratches Pilfer.
The beggar trips Pilfer, sending him to the ground.
The beggar's trip scratches Pilfer.

<<30000>>
```

</details>

### Step 556: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 117, port 117.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 557: `Harnessimp: rngseed 140011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 558: `Pilfer: disarm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer disarms the beggar!

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You disarm the beggar!
The beggar is in excellent condition.

<<29992>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disarms the beggar!

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer disarms the beggar!

<<30000>>
```

</details>

### Step 559: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 560: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29992>>
```

</details>

### Step 561: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 98, port 98.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 562: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29992/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 563: `Harnessimp: stat char beggar`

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

### Step 564: `Harnessimp: restore room`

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

### Step 565: `Harnessimp: purge`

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

### Step 566: `Harnessimp: load mob 3065`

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

### Step 567: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 568: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 569: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 570: `Harnessimp: rngseed 140012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 571: `Harnessimp: force beggar kill Pilfer`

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

### Step 572: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12, port 12.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 573: `Harnessimp: rngseed 140013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 574: `Pilfer: disarm`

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

### Step 575: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 576: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 577: `Harnessimp: rngstat`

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

### Step 578: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 579: `Harnessimp: stat char beggar`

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

### Step 580: `Harnessimp: restore room`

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

### Step 581: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 582: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 583: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 584: `Harnessimp: load obj 3011`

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

### Step 585: `Harnessimp: give bread Pilfer`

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

### Step 586: `Harnessimp: rngseed 140014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 587: `Pilfer: envenom bread`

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

### Step 588: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 589: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 590: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 205, port 205.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 591: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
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

### Step 592: `Pilfer: drop bread`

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

### Step 593: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 594: `Harnessimp: restore room`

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

### Step 595: `Harnessimp: rngseed 140015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 596: `Pilfer: envenom dagger`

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

### Step 598: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 599: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 201, port 201.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 600: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 601: `Harnessimp: restore room`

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

### Step 602: `Harnessimp: load obj 3061`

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

### Step 603: `Harnessimp: give cap Pilfer`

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

### Step 604: `Harnessimp: rngseed 140016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 605: `Pilfer: envenom cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't poison a leather cap.

<<30000>>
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

### Step 607: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 608: `Harnessimp: rngstat`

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

### Step 609: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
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

### Step 610: `Pilfer: drop cap`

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

### Step 611: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 612: `Harnessimp: restore room`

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

### Step 613: `Harnessimp: purge`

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

### Step 614: `Harnessimp: load mob 3065`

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

### Step 615: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 616: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 617: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 618: `Harnessimp: rngseed 140017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 619: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The beggar trips Pilfer, sending him to the ground.
The beggar's trip scratches Pilfer.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
The beggar trips you and you go down!
The beggar's trip scratches you.
The beggar is in excellent condition.

<<29996>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Pilfer, sending him to the ground.
The beggar's trip scratches Pilfer.

<<30000>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Pilfer, sending him to the ground.
The beggar's trip scratches Pilfer.

<<30000>>
```

</details>

### Step 620: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12, port 12.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 621: `Harnessimp: rngseed 140018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 622: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's kick misses the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your kick misses the beggar.
The beggar is in excellent condition.

<<29996>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick misses the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick misses the beggar.

<<30000>>
```

</details>

### Step 623: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 624: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29996>>
```

</details>

### Step 625: `Harnessimp: rngstat`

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

### Step 626: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29996/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 627: `Harnessimp: stat char beggar`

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

### Step 628: `Harnessimp: restore room`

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

### Step 629: `Harnessimp: rngseed 140019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 630: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't fighting anyone.

<<30000>>
```

</details>

### Step 631: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 632: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 633: `Harnessimp: rngstat`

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

### Step 634: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 635: `Harnessimp: restore room`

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

### Step 636: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 637: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 638: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 640: `Harnessimp: load mob 3065`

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

### Step 641: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 642: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 643: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 644: `Targo: follow Brawler`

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

### Step 645: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 646: `Brawler: group Targo`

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

### Step 647: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 648: `Harnessimp: force beggar kill Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The beggar trips Targo, sending him to the ground.
The beggar's trip grazes Targo.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Targo, sending him to the ground.
The beggar's trip grazes Targo.

<<30000>>
```

</details>

#### Brawler

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Targo, sending him to the ground.
The beggar's trip grazes Targo.

<<30000>>
```

</details>

#### Targo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar trips you and you go down!
The beggar's trip grazes you.
The beggar is in excellent condition.

<<29995>>
```

</details>

### Step 649: `Harnessimp: rngseed 140020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 650: `Brawler: rescue Targo`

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

<<29995>>
```

</details>

### Step 651: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 652: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 653: `Harnessimp: rngstat`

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

### Step 654: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 155  bash: 155  slash: 155  magic: 159
Hit: 8  Dam: 8  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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
Spell: 'berserk' modifies armor class by 60 for 1 hours with bits berserk, level 30.
Spell: 'berserk' modifies damage roll by 6 for 1 hours with bits berserk, level 30.
Spell: 'berserk' modifies hit roll by 6 for 1 hours with bits berserk, level 30.

<<20>>
```

</details>

### Step 655: `Harnessimp: stat char beggar`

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

### Step 656: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 29995/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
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

### Step 657: `Targo: follow self`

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

<<29995>>
```

</details>

### Step 658: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29995>>
```

</details>

### Step 659: `Harnessimp: restore room`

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

### Step 660: `Harnessimp: rngseed 140021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 661: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
That person is not fighting right now.

<<30000>>
```

</details>

### Step 662: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 663: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 664: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 665: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 155  bash: 155  slash: 155  magic: 159
Hit: 8  Dam: 8  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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
Spell: 'berserk' modifies armor class by 60 for 1 hours with bits berserk, level 30.
Spell: 'berserk' modifies damage roll by 6 for 1 hours with bits berserk, level 30.
Spell: 'berserk' modifies hit roll by 6 for 1 hours with bits berserk, level 30.

<<20>>
```

</details>

### Step 666: `Harnessimp: stat char Targo`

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

### Step 667: `Harnessimp: restore room`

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

### Step 668: `Harnessimp: purge`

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

### Step 669: `Harnessimp: load mob 3065`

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

### Step 670: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 671: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 672: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 673: `Harnessimp: rngseed 140022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 674: `Pilfer: trip beggar`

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

### Step 675: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 676: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 677: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 194, port 194.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 678: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 679: `Harnessimp: stat char beggar`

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

### Step 681: `Harnessimp: rngseed 140023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 682: `Pilfer: trip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 683: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 684: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 685: `Harnessimp: rngstat`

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

### Step 686: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 999  Silver: 57  Exp: 30000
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

### Step 687: `Harnessimp: restore room`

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

### Step 688: `Harnessimp: rngseed 140024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140024.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 689: `Pilfer: hide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to hide.

<<30000>>
```

</details>

### Step 690: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 691: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 692: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 98, port 98.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 693: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 694: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 695: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 696: `Harnessimp: restore room`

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

### Step 697: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 698: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 699: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 700: `Harnessimp: rngseed 140025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 701: `Pilfer: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<30000>>
```

</details>

### Step 702: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 703: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 704: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 705: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 706: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 707: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 708: `Harnessimp: restore room`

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

### Step 709: `Harnessimp: purge`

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

### Step 710: `Harnessimp: load mob 3065`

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

### Step 711: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 712: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 713: `Harnessimp: load obj 3061`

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

### Step 714: `Harnessimp: give cap beggar`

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

### Step 715: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 716: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 717: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 718: `Harnessimp: rngseed 140026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 719: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 75 silver and 41 gold coins.

<<30000>>
```

</details>

### Step 720: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 721: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 722: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 204, port 204.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 723: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1040  Silver: 132  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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

### Step 724: `Harnessimp: stat char beggar`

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
Lv: 30  Class: mobile  Align: 400  Gold: 59  Silver: 175  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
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

### Step 725: `Harnessimp: restore room`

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

### Step 726: `Harnessimp: purge`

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

### Step 727: `Harnessimp: load mob 3065`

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

### Step 728: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 729: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 730: `Harnessimp: load obj 3061`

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

### Step 731: `Harnessimp: give cap beggar`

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

### Step 732: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 733: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 734: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 735: `Harnessimp: rngseed 140027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140027.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 736: `Pilfer: steal cap beggar`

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

### Step 737: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 738: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 739: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 206, port 206.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 740: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1040  Silver: 132  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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

### Step 741: `Harnessimp: stat char beggar`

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

### Step 742: `Harnessimp: restore room`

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

### Step 743: `Harnessimp: purge`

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

### Step 744: `Harnessimp: load mob 3065`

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

### Step 745: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 746: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 747: `Harnessimp: load obj 3061`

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

### Step 748: `Harnessimp: give cap beggar`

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

### Step 749: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 750: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 751: `Harnessimp: force beggar sleep`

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

### Step 752: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 753: `Harnessimp: rngseed 140028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 754: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 50 silver and 11 gold coins.

<<30000>>
```

</details>

### Step 755: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 756: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 757: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 202, port 202.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 758: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 8  Carry weight: 59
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

### Step 759: `Harnessimp: stat char beggar`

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
Lv: 30  Class: mobile  Align: 400  Gold: 89  Silver: 200  Exp: 0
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

### Step 760: `Harnessimp: restore room`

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

### Step 762: `Harnessimp: load mob 3065`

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

### Step 763: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 764: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 765: `Harnessimp: load obj 3061`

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

### Step 766: `Harnessimp: give cap beggar`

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

### Step 767: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 768: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 769: `Harnessimp: force beggar sleep`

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

### Step 771: `Harnessimp: rngseed 140029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 772: `Pilfer: steal cap beggar`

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

### Step 773: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 774: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 775: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 221, port 221.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 776: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 9  Carry weight: 60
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

### Step 777: `Harnessimp: stat char beggar`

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

### Step 778: `Harnessimp: restore room`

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

### Step 779: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 780: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 781: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 782: `Harnessimp: rngseed 140030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 783: `Pilfer: steal gold Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't in a clan, leave them alone.

<<30000>>
```

</details>

### Step 784: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 785: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 786: `Harnessimp: rngstat`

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

### Step 787: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 9  Carry weight: 60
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

### Step 788: `Harnessimp: stat char Targo`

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

### Step 789: `Harnessimp: restore room`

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

### Step 790: `Harnessimp: load obj 3033`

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

### Step 791: `Harnessimp: set obj box v1 13`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 792: `Harnessimp: set obj box v2 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 793: `Harnessimp: drop box`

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

### Step 794: `Harnessimp: rngseed 140031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 795: `Pilfer: pick box`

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

### Step 796: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 797: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 798: `Harnessimp: rngstat`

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

### Step 799: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 9  Carry weight: 60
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

### Step 800: `Harnessimp: purge`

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

### Step 801: `Harnessimp: restore room`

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

### Step 803: `Pilfer: look Targo`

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

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 9  Carry weight: 60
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

### Step 808: `Harnessimp: stat char Targo`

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

### Step 809: `Harnessimp: restore room`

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

### Step 810: `Harnessimp: purge`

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

### Step 811: `Harnessimp: load mob 3065`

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

### Step 812: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 813: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 814: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 815: `Harnessimp: load obj 3044`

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

### Step 816: `Harnessimp: give wand Pilfer`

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

### Step 817: `Pilfer: hold wand`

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

### Step 818: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 819: `Harnessimp: rngseed 140033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140033.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 820: `Pilfer: zap beggar`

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

### Step 821: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 822: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 823: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 213, port 213.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 824: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 10  Carry weight: 61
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

### Step 825: `Harnessimp: stat char beggar`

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

### Step 826: `Pilfer: remove wand`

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

### Step 827: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 828: `Pilfer: drop wand`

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

### Step 829: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 832: `Harnessimp: load mob 3065`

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

### Step 833: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 834: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 835: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 836: `Harnessimp: load obj 1373`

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

### Step 837: `Harnessimp: give figurine Pilfer`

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

### Step 838: `Pilfer: hold figurine`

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

### Step 839: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 840: `Harnessimp: rngseed 140034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 841: `Pilfer: brandish`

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

### Step 842: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 843: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 844: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 206, port 206.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 845: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 10  Carry weight: 64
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

### Step 846: `Harnessimp: stat char beggar`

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

### Step 847: `Pilfer: remove figurine`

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

### Step 848: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 849: `Pilfer: drop figurine`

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

### Step 850: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 851: `Harnessimp: restore room`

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

### Step 852: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 853: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 854: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 855: `Harnessimp: load obj 3040`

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

### Step 856: `Harnessimp: give scroll Pilfer`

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

### Step 858: `Harnessimp: give cap Pilfer`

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

### Step 859: `Harnessimp: rngseed 140035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 860: `Pilfer: recite scroll cap`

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

### Step 861: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 862: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 863: `Harnessimp: rngstat`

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

### Step 864: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 10  Carry weight: 61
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

### Step 865: `Pilfer: drop cap`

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

### Step 866: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 867: `Harnessimp: restore room`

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

### Step 868: `Harnessimp: rngseed 140036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 869: `Pilfer: recall`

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

### Step 870: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 871: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 872: `Harnessimp: rngstat`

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

### Step 873: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 9  Carry weight: 60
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

### Step 874: `Harnessimp: transfer Pilfer`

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

### Step 875: `Harnessimp: restore room`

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

### Step 876: `Harnessimp: purge`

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

### Step 877: `Harnessimp: load mob 3065`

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

### Step 878: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 879: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 880: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 881: `Harnessimp: rngseed 140037`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140037.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 882: `Harnessimp: force beggar kill Pilfer`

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

### Step 883: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10, port 10.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 884: `Harnessimp: rngseed 140038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140038.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 885: `Pilfer: recall`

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

<<30000>>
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

### Step 886: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 887: `Pilfer: wait_out`

Passes: stock 4 (prompt), port 4 (prompt) (ran 4).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 888: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 889: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 1051  Silver: 182  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 9  Carry weight: 60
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

### Step 890: `Harnessimp: stat char beggar`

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

### Step 891: `Harnessimp: transfer Pilfer`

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

<<30000>>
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

### Step 893: `Harnessimp: set char Pilfer gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 894: `Harnessimp: transfer Pilfer 3010`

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

### Step 895: `Harnessimp: rngseed 140039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140039.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 896: `Pilfer: list`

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

### Step 897: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 898: `Harnessimp: rngstat`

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

### Step 899: `Harnessimp: rngseed 140040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140040.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 900: `Pilfer: buy bag`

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

### Step 901: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 902: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 903: `Harnessimp: rngseed 140041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140041.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 904: `Pilfer: buy 2*box`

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

### Step 905: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 906: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 108, port 108.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 907: `Harnessimp: rngseed 140042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140042.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 908: `Pilfer: sell bag`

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

### Step 909: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 910: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 911: `Harnessimp: rngseed 140043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140043.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 912: `Pilfer: value box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
The grocer tells you 'I'll give you 6 silver and 0 gold coins for a box'.

<<30000>>
```

</details>

### Step 913: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 914: `Harnessimp: rngstat`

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

### Step 915: `Harnessimp: rngseed 140044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140044.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 916: `Pilfer: sell box`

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

### Step 917: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 918: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5, port 5.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 919: `Harnessimp: transfer Pilfer`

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

### Step 920: `Harnessimp: rngseed 142100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142100.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 921: `Harnessimp: advance Pilfer 51`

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

### Step 922: `Harnessimp: set skill Pilfer all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 923: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 924: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 925: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 926: `Harnessimp: advance Brawler 51`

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

### Step 927: `Harnessimp: set skill Brawler all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 928: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 929: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 930: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 931: `Harnessimp: advance Targo 51`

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

### Step 932: `Harnessimp: set skill Targo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 933: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 934: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 935: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 936: `Harnessimp: restore room`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.
You feel your pulse slow down.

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

### Step 937: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 453, port 453.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 938: `Harnessimp: purge`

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

### Step 939: `Harnessimp: load mob 3065`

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

### Step 940: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 941: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 942: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 943: `Harnessimp: rngseed 142101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142101.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 944: `Pilfer: backstab beggar`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
Your backstab injures the beggar.
The poison on a sub issue dagger has worn off.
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

### Step 945: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 946: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 947: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 216, port 216.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 948: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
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

### Step 949: `Harnessimp: stat char beggar`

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

### Step 950: `Harnessimp: restore room`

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

### Step 951: `Harnessimp: rngseed 142102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142102.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 952: `Pilfer: backstab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Backstab whom?

<<30000>>
```

</details>

### Step 953: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 954: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 955: `Harnessimp: rngstat`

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

### Step 956: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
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

### Step 957: `Harnessimp: restore room`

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

### Step 958: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 959: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 960: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 962: `Harnessimp: load mob 3065`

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

### Step 963: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 964: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 965: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 966: `Harnessimp: rngseed 142103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142103.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 967: `Brawler: bash beggar`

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

### Step 968: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 969: `Brawler: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 970: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 111, port 111.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 971: `Harnessimp: stat char Brawler`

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
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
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

### Step 972: `Harnessimp: stat char beggar`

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

### Step 973: `Harnessimp: restore room`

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

### Step 974: `Harnessimp: rngseed 142104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142104.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 975: `Brawler: bash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 976: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 977: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 978: `Harnessimp: rngstat`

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

### Step 979: `Harnessimp: stat char Brawler`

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
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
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

### Step 980: `Harnessimp: restore room`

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

### Step 981: `Harnessimp: rngseed 142105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142105.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 982: `Brawler: berserk`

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

### Step 983: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 984: `Brawler: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 985: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 115, port 115.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 986: `Harnessimp: stat char Brawler`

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
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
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
Spell: 'berserk' modifies armor class by 100 for 6 hours with bits berserk, level 51.
Spell: 'berserk' modifies damage roll by 10 for 6 hours with bits berserk, level 51.
Spell: 'berserk' modifies hit roll by 10 for 6 hours with bits berserk, level 51.

<<20>>
```

</details>

### Step 987: `Harnessimp: restore room`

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

### Step 988: `Harnessimp: purge`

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

### Step 989: `Harnessimp: load mob 3065`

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

### Step 990: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 991: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 992: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 993: `Harnessimp: rngseed 142106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142106.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 994: `Harnessimp: force beggar kill Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The beggar trips Brawler, sending him to the ground.
The beggar's trip scratches Brawler.
Ok.

<<20>>
```

</details>

#### Pilfer

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Brawler, sending him to the ground.
The beggar's trip scratches Brawler.

<<30000>>
```

</details>

#### Brawler

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar trips you and you go down!
The beggar's trip scratches you.
The beggar is in excellent condition.

<<29998>>
```

</details>

#### Targo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar trips Brawler, sending him to the ground.
The beggar's trip scratches Brawler.

<<30000>>
```

</details>

### Step 995: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18, port 18.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 996: `Harnessimp: rngseed 142107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142107.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 997: `Brawler: berserk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text
You get a little madder.
The beggar is in excellent condition.

<<29998>>
```

</details>

### Step 998: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 999: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29998>>
```

</details>

### Step 1000: `Harnessimp: rngstat`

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

### Step 1001: `Harnessimp: stat char Brawler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Brawler
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 29998/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 51000
Armor: pierce: 195  bash: 195  slash: 195  magic: 199
Hit: 12  Dam: 12  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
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
Spell: 'berserk' modifies armor class by 100 for 6 hours with bits berserk, level 51.
Spell: 'berserk' modifies damage roll by 10 for 6 hours with bits berserk, level 51.
Spell: 'berserk' modifies hit roll by 10 for 6 hours with bits berserk, level 51.

<<20>>
```

</details>

### Step 1002: `Harnessimp: stat char beggar`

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

### Step 1003: `Harnessimp: restore room`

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

### Step 1004: `Harnessimp: purge`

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

### Step 1005: `Harnessimp: load mob 3065`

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

### Step 1006: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1007: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1008: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1009: `Harnessimp: rngseed 142108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142108.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1010: `Pilfer: dirt beggar`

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

### Step 1011: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1012: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1013: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 111, port 111.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1014: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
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

### Step 1015: `Harnessimp: stat char beggar`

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

### Step 1016: `Harnessimp: restore room`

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

### Step 1017: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1018: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1019: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1020: `Harnessimp: rngseed 142109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142109.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1021: `Pilfer: dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't in combat!

<<30000>>
```

</details>

### Step 1022: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1023: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1024: `Harnessimp: rngstat`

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

### Step 1025: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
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

### Step 1026: `Harnessimp: restore room`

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

### Step 1028: `Harnessimp: load mob 3065`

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

### Step 1029: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1030: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1031: `Harnessimp: load obj 3021`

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

### Step 1032: `Harnessimp: give small beggar`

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

### Step 1033: `Harnessimp: force beggar wield small`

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

### Step 1034: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1035: `Harnessimp: rngseed 142110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142110.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1036: `Harnessimp: force beggar kill Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
Pilfer's pierce scratches the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
You dodge the beggar's attack.
Your pierce scratches the beggar.
The poison on a sub issue dagger has worn off.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's pierce scratches the beggar.

<<30000>>
```

</details>

### Step 1037: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 36, port 36.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1038: `Harnessimp: rngseed 142111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142111.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1039: `Pilfer: disarm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer tries to disarm the beggar, but fails.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You fail to disarm the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer tries to disarm the beggar, but fails.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer tries to disarm the beggar, but fails.

<<30000>>
```

</details>

### Step 1040: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1041: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1042: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 195, port 195.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1043: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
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

### Step 1044: `Harnessimp: stat char beggar`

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

### Step 1045: `Harnessimp: restore room`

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

### Step 1047: `Harnessimp: load mob 3065`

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

### Step 1048: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1049: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1050: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1051: `Harnessimp: rngseed 142112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142112.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1052: `Harnessimp: force beggar kill Pilfer`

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

<<29999>>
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

### Step 1053: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11, port 11.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1054: `Harnessimp: rngseed 142113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142113.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1055: `Pilfer: disarm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your opponent is not wielding a weapon.
The beggar is in excellent condition.

<<29999>>
```

</details>

### Step 1056: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1057: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29999>>
```

</details>

### Step 1058: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 100, port 100.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1059: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29999/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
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

### Step 1060: `Harnessimp: stat char beggar`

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

### Step 1061: `Harnessimp: restore room`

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

### Step 1062: `Harnessimp: load obj 3011`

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

### Step 1063: `Harnessimp: give bread Pilfer`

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

### Step 1064: `Harnessimp: rngseed 142114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142114.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1065: `Pilfer: envenom bread`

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

### Step 1066: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1067: `Pilfer: wait_out`

Passes: stock 7 (prompt), port 7 (prompt) (ran 7).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text

The poison on a sub issue dagger dries up.

<<30000>>
```

</details>

### Step 1068: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 301, port 301.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1069: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 10  Carry weight: 60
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

### Step 1070: `Pilfer: drop bread`

Passes: stock 27 (prompt), port 27 (prompt) (ran 27).

**lagged**: a prompt came after pass 1. The command waited on a wait state or behind an earlier line, so this step may hold other output, and a reply may land in a later step.

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1071: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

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

### Step 1072: `Harnessimp: restore room`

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

### Step 1073: `Harnessimp: rngseed 142115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142115.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1074: `Pilfer: envenom dagger`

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

### Step 1075: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1076: `Pilfer: wait_out`

Passes: stock 36 (prompt), port 36 (prompt) (ran 36).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1077: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 86, port 86.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1078: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 1079: `Harnessimp: restore room`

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

### Step 1080: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1081: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1082: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1083: `Harnessimp: load obj 3061`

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

### Step 1084: `Harnessimp: give cap Pilfer`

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

### Step 1085: `Harnessimp: rngseed 142116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142116.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1086: `Pilfer: envenom cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't poison a leather cap.

<<30000>>
```

</details>

### Step 1087: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1088: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1089: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26, port 26.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1090: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 10  Carry weight: 60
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

### Step 1091: `Pilfer: drop cap`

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

### Step 1092: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1093: `Harnessimp: restore room`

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

### Step 1094: `Harnessimp: purge`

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

### Step 1095: `Harnessimp: load mob 3065`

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

### Step 1096: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1097: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1098: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1099: `Harnessimp: rngseed 142117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142117.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1100: `Harnessimp: force beggar kill Pilfer`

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

### Step 1101: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8, port 8.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1102: `Harnessimp: rngseed 142118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142118.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's pierce misses the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
Your pierce misses the beggar.
The beggar is in excellent condition.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's pierce misses the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's pierce misses the beggar.

<<30000>>
```

</details>

### Step 1103: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilfer's kick injures the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your kick injures the beggar.
The beggar has a few scratches.

<<30000>>
```

</details>

#### Brawler

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick injures the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilfer's kick injures the beggar.

<<30000>>
```

</details>

### Step 1104: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1105: `Pilfer: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1106: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 51, port 51.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1107: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 1108: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29987/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 1109: `Harnessimp: restore room`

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

### Step 1110: `Harnessimp: rngseed 142119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142119.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1111: `Pilfer: kick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't fighting anyone.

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

### Step 1113: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1114: `Harnessimp: rngstat`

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

### Step 1115: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 1116: `Harnessimp: restore room`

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

### Step 1117: `Harnessimp: purge`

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

### Step 1118: `Harnessimp: load mob 3065`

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

### Step 1119: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1120: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1121: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1122: `Targo: follow Brawler`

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

### Step 1123: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1124: `Brawler: group Targo`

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

### Step 1125: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1126: `Harnessimp: force beggar kill Targo`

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

### Step 1127: `Harnessimp: rngseed 142120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142120.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The beggar's beating grazes Targo.
Targo's slash scratches the beggar.
Targo's slash grazes the beggar.

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Targo.
Targo's slash scratches the beggar.
Targo's slash grazes the beggar.

<<30000>>
```

</details>

#### Brawler

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Targo.
Targo's slash scratches the beggar.
Targo's slash grazes the beggar.

<<30000>>
```

</details>

#### Targo

Same on both (8 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes you.
Your slash scratches the beggar.
Your slash grazes the beggar.
The beggar dodges your attack.
The beggar has a few scratches.

<<29995>>
```

</details>

### Step 1128: `Brawler: rescue Targo`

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
The beggar has a few scratches.

<<30000>>
```

</details>

#### Targo

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawler rescues you!

<<29995>>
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
RNG calls stock 60, port 60.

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
Spell: 'berserk' modifies hit roll by 10 for 5 hours with bits berserk, level 50.

<<20>>
```

</details>

### Step 1133: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29991/30000  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 1134: `Harnessimp: stat char Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Targo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 29995/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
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
Master: Brawler  Leader: Brawler  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 1135: `Targo: follow self`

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

<<29995>>
```

</details>

### Step 1136: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29995>>
```

</details>

### Step 1137: `Harnessimp: restore room`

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

### Step 1138: `Harnessimp: rngseed 142121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142121.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1139: `Brawler: rescue Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (3 lines).

<details><summary>output</summary>

```text
That person is not fighting right now.

<<30000>>
```

</details>

### Step 1140: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1141: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1142: `Harnessimp: rngstat`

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

### Step 1143: `Harnessimp: stat char Brawler`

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
Spell: 'berserk' modifies hit roll by 10 for 5 hours with bits berserk, level 50.

<<20>>
```

</details>

### Step 1144: `Harnessimp: stat char Targo`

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

### Step 1145: `Harnessimp: restore room`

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

### Step 1146: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1147: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1148: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 1150: `Harnessimp: load mob 3065`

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

### Step 1151: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1152: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1153: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1154: `Harnessimp: rngseed 142122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142122.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1155: `Pilfer: trip beggar`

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

### Step 1156: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1157: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 58, port 58.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1159: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 1160: `Harnessimp: stat char beggar`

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

### Step 1161: `Harnessimp: restore room`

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

### Step 1162: `Harnessimp: rngseed 142123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142123.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1163: `Pilfer: trip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
But you aren't fighting anyone!

<<30000>>
```

</details>

### Step 1164: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1165: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1166: `Harnessimp: rngstat`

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

### Step 1167: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1000  Silver: 108  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 1168: `Harnessimp: restore room`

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

### Step 1169: `Harnessimp: rngseed 142124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142124.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1170: `Pilfer: hide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to hide.

<<30000>>
```

</details>

### Step 1171: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1172: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1173: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26, port 26.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1174: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1175: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 1176: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 1178: `Harnessimp: rngseed 142125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142125.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1179: `Pilfer: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<30000>>
```

</details>

### Step 1180: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1181: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1182: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1183: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1184: `Pilfer: visible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 1185: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1186: `Harnessimp: restore room`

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

### Step 1187: `Harnessimp: purge`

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

### Step 1188: `Harnessimp: load mob 3065`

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

### Step 1189: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1190: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1191: `Harnessimp: load obj 3061`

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

### Step 1192: `Harnessimp: give cap beggar`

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

### Step 1193: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1194: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1195: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1196: `Harnessimp: rngseed 142126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142126.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1197: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 162 silver and 40 gold coins.

<<30000>>
```

</details>

### Step 1198: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1199: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1200: `Harnessimp: rngstat`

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

### Step 1201: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1040  Silver: 270  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 9  Carry weight: 62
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

### Step 1202: `Harnessimp: stat char beggar`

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
Lv: 51  Class: mobile  Align: 400  Gold: 60  Silver: 88  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 4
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

### Step 1203: `Harnessimp: restore room`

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

### Step 1204: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1205: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1206: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1207: `Harnessimp: purge`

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

### Step 1208: `Harnessimp: load mob 3065`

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

### Step 1209: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1210: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1211: `Harnessimp: load obj 3061`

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

### Step 1212: `Harnessimp: give cap beggar`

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

### Step 1213: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1214: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1215: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1216: `Harnessimp: rngseed 142127`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142127.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1217: `Pilfer: steal cap beggar`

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

### Step 1218: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1219: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1220: `Harnessimp: rngstat`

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

### Step 1221: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1040  Silver: 270  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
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

### Step 1222: `Harnessimp: stat char beggar`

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

### Step 1223: `Harnessimp: restore room`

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

### Step 1225: `Harnessimp: load mob 3065`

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

### Step 1226: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1227: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1228: `Harnessimp: load obj 3061`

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

### Step 1229: `Harnessimp: give cap beggar`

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

### Step 1230: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1231: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1232: `Harnessimp: force beggar sleep`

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

### Step 1233: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1234: `Harnessimp: rngseed 142128`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142128.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1235: `Pilfer: steal gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
Bingo!  You got 75 silver and 15 gold coins.

<<30000>>
```

</details>

### Step 1236: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1237: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1238: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 60, port 60.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1239: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 9  Carry weight: 63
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

### Step 1240: `Harnessimp: stat char beggar`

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
Lv: 51  Class: mobile  Align: 400  Gold: 85  Silver: 175  Exp: 0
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

### Step 1241: `Harnessimp: restore room`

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

### Step 1243: `Harnessimp: load mob 3065`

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

### Step 1244: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1245: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1246: `Harnessimp: load obj 3061`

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

### Step 1247: `Harnessimp: give cap beggar`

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

### Step 1248: `Harnessimp: set char beggar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1249: `Harnessimp: set char beggar silver 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1250: `Harnessimp: force beggar sleep`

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

### Step 1251: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1252: `Harnessimp: rngseed 142129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142129.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1253: `Pilfer: steal cap beggar`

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

### Step 1254: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1255: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1256: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 57, port 57.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1257: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 10  Carry weight: 64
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

### Step 1258: `Harnessimp: stat char beggar`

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

### Step 1259: `Harnessimp: restore room`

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

### Step 1260: `Harnessimp: rngseed 142130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142130.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1261: `Pilfer: steal gold Targo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't in a clan, leave them alone.

<<30000>>
```

</details>

### Step 1262: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1263: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1264: `Harnessimp: rngstat`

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

### Step 1265: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 10  Carry weight: 64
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

### Step 1266: `Harnessimp: stat char Targo`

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

### Step 1267: `Harnessimp: restore room`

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

### Step 1268: `Harnessimp: load obj 3033`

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

### Step 1269: `Harnessimp: set obj box v1 13`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1270: `Harnessimp: set obj box v2 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1271: `Harnessimp: drop box`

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

### Step 1272: `Harnessimp: rngseed 142131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142131.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1273: `Pilfer: pick box`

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

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1276: `Harnessimp: rngstat`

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
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 10  Carry weight: 64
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

### Step 1279: `Harnessimp: restore room`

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

### Step 1280: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1281: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1282: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1283: `Harnessimp: rngseed 142132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142132.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1284: `Pilfer: look Targo`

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

### Step 1285: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1286: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1287: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1288: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 10  Carry weight: 64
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

### Step 1289: `Harnessimp: stat char Targo`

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

### Step 1290: `Harnessimp: restore room`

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

### Step 1292: `Harnessimp: load mob 3065`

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

### Step 1293: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1294: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1295: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1296: `Harnessimp: load obj 3044`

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

### Step 1297: `Harnessimp: give wand Pilfer`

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

### Step 1298: `Pilfer: hold wand`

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

### Step 1299: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1300: `Harnessimp: rngseed 142133`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142133.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1301: `Pilfer: zap beggar`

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

### Step 1302: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1303: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1304: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 58, port 58.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1305: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 11  Carry weight: 65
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

### Step 1306: `Harnessimp: stat char beggar`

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

### Step 1307: `Pilfer: remove wand`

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

### Step 1308: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1309: `Pilfer: drop wand`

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

### Step 1310: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 1313: `Harnessimp: load mob 3065`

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

### Step 1314: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1315: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1316: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1317: `Harnessimp: load obj 1373`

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

### Step 1318: `Harnessimp: give figurine Pilfer`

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

### Step 1319: `Pilfer: hold figurine`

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

### Step 1320: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1321: `Harnessimp: rngseed 142134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142134.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1322: `Pilfer: brandish`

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

### Step 1323: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1324: `Pilfer: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1325: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 64, port 64.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1326: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 11  Carry weight: 68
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

### Step 1327: `Harnessimp: stat char beggar`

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

### Step 1328: `Pilfer: remove figurine`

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

### Step 1329: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1330: `Pilfer: drop figurine`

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

### Step 1331: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1332: `Harnessimp: restore room`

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

### Step 1333: `Harnessimp: load obj 3040`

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

### Step 1334: `Harnessimp: give scroll Pilfer`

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

### Step 1335: `Harnessimp: load obj 3061`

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

### Step 1336: `Harnessimp: give cap Pilfer`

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

### Step 1337: `Harnessimp: rngseed 142135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142135.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1338: `Pilfer: recite scroll cap`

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

### Step 1339: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1340: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1341: `Harnessimp: rngstat`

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

### Step 1342: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 11  Carry weight: 65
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

### Step 1343: `Pilfer: drop cap`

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

### Step 1344: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1345: `Harnessimp: restore room`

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

### Step 1346: `Harnessimp: rngseed 142136`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142136.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1347: `Pilfer: recall`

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

### Step 1348: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1349: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1350: `Harnessimp: rngstat`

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

### Step 1351: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3001
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 30000/30000  Mana: 30000/30000  Move: 15000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 10  Carry weight: 64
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

### Step 1352: `Harnessimp: transfer Pilfer`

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

### Step 1353: `Harnessimp: restore room`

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

### Step 1354: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1355: `Brawler: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1356: `Targo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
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

### Step 1358: `Harnessimp: load mob 3065`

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

### Step 1359: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1360: `Harnessimp: set char beggar level 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1361: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1362: `Harnessimp: rngseed 142137`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142137.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1363: `Harnessimp: force beggar kill Pilfer`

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

### Step 1364: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10, port 10.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The beggar's beating scratches Pilfer.

<<20>>
```

</details>

#### Pilfer

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
The beggar dodges your attack.
The beggar is in excellent condition.

<<29999>>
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

### Step 1365: `Harnessimp: rngseed 142138`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142138.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1366: `Pilfer: recall`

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

<<29999>>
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

### Step 1367: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1368: `Pilfer: wait_out`

Passes: stock 4 (prompt), port 4 (prompt) (ran 4).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<29999>>
```

</details>

### Step 1369: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1370: `Harnessimp: stat char Pilfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilfer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 29999/30000  Mana: 30000/30000  Move: 30000/30000  Practices: 55
Lv: 51  Class: thief  Align: 0  Gold: 1055  Silver: 345  Exp: 51000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 10  Carry weight: 64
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

### Step 1371: `Harnessimp: stat char beggar`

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

### Step 1372: `Harnessimp: transfer Pilfer`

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
Targo the Knight Hero is here.
Brawler the Knight Hero is here.
Harnessimp the Swordpupil is here.

<<29999>>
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

### Step 1373: `Harnessimp: restore room`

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

### Step 1374: `Harnessimp: set char Pilfer gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1375: `Harnessimp: transfer Pilfer 3010`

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

### Step 1376: `Harnessimp: rngseed 142139`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142139.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1377: `Pilfer: list`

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

### Step 1378: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1379: `Harnessimp: rngstat`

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

### Step 1380: `Harnessimp: rngseed 142140`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142140.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1381: `Pilfer: buy bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a bag for 10 silver.

<<30000>>
```

</details>

### Step 1382: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1383: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1384: `Harnessimp: rngseed 142141`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142141.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1385: `Pilfer: buy 2*box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the grocer.
You buy a box[2] for 80 silver.

<<30000>>
```

</details>

### Step 1386: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1387: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 118, port 118.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1388: `Harnessimp: rngseed 142142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142142.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1389: `Pilfer: sell bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a bag for 4 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 1390: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1391: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1392: `Harnessimp: rngseed 142143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142143.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1393: `Pilfer: value box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (3 lines).

<details><summary>output</summary>

```text
The grocer tells you 'I'll give you 6 silver and 0 gold coins for a box'.

<<30000>>
```

</details>

### Step 1394: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1395: `Harnessimp: rngstat`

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

### Step 1396: `Harnessimp: rngseed 142144`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142144.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1397: `Pilfer: sell box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (4 lines).

<details><summary>output</summary>

```text
You haggle with the shopkeeper.
You sell a box for 7 silver and 0 gold pieces.

<<30000>>
```

</details>

### Step 1398: `Pilfer: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 1399: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3, port 3.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1400: `Harnessimp: transfer Pilfer`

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

### Step 1401: `Harnessimp: rngseed 146000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 146000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1402: `Harnessimp: set char Pilfer hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1403: `Harnessimp: set char Pilfer mana 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1404: `Harnessimp: set char Pilfer move 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1405: `Harnessimp: restore Pilfer`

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

### Step 1406: `Harnessimp: set char Pilfer hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1407: `Harnessimp: set char Pilfer mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1408: `Harnessimp: set char Pilfer move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1409: `Harnessimp: set char Brawler hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1410: `Harnessimp: set char Brawler mana 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1411: `Harnessimp: set char Brawler move 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1412: `Harnessimp: restore Brawler`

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

### Step 1413: `Harnessimp: set char Brawler hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1414: `Harnessimp: set char Brawler mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1415: `Harnessimp: set char Brawler move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1416: `Harnessimp: set char Targo hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1417: `Harnessimp: set char Targo mana 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1418: `Harnessimp: set char Targo move 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1419: `Harnessimp: restore Targo`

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

### Step 1420: `Harnessimp: set char Targo hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1421: `Harnessimp: set char Targo mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1422: `Harnessimp: set char Targo move 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1423: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1424: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 376, port 376.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1425: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1426: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 503, port 503.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1427: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1428: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 740, port 740.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1429: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1430: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 861, port 861.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1431: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1432: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 988, port 988.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1433: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1434: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1242, port 1242.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1435: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1436: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1372, port 1372.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1437: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1438: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1489, port 1489.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1439: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1440: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1713, port 1713.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1441: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1442: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1826, port 1826.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1443: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1444: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1936, port 1936.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1445: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 1446: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2170, port 2170.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1447: `Pilfer: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilfer

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Pilfer the Assassin Hero, level 51, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 1016/30000 hit, 1008/30000 mana, 1051/30000 movement.
You have 55 practices and 53 training sessions.
You are carrying 10/102 items with weight 62/257 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
You have scored 51000 exp, and have 1000 gold and 266 silver coins.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Hitroll: 1  Damroll: 0.
Alignment: 0.  You are neutral.

<<1016>>
```

</details>

### Step 1448: `Brawler: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawler

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Brawler the Knight Hero, level 51, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 1011/30000 hit, 1006/30000 mana, 1051/30000 movement.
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

<<1011>>
```

</details>

### Step 1449: `Targo: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Targo

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Targo the Knight Hero, level 51, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 1018/30000 hit, 1006/30000 mana, 1051/30000 movement.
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

<<1018>>
```

</details>

### Step 1450: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Allowed in this run

- 15.1 and 15.2 (`Harnessimp: guild Pilfer rom`): PORT-DESIGN under "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds "You are now a member of clan Rom." and never sends it; the port sends it with a prompt. The sweep puts the thief in a clan because stock do_steal fails for a thief outside one (act_obj.c 2184-2187).

### Lagged steps

Steps 255, 1070. Each one follows a wait_out that a tick's output ended early (an affect wearing off, "The poison on ... dries up.", or a fight round's prompt): the runner ends a step at the first sentinel prompt, so the next command waited out the rest of the lag. The output and the pass counts are the same on both servers, so nothing is hidden; the reply only moved one step later.

### Fixed before this run (Task 13)

Earlier runs of this sweep found these hunks. Each is a port bug, fixed test-first; the final run above has none of them.

| Hunk then | Step | Stock | Port | Class | Fix |
|---|---|---|---|---|---|
| 949.1 | Harnessimp: stat char beggar (after Pilfer: backstab beggar, level 51) | Hp: 29984/30000 | Hp: 29986/30000 | DIVERGENCE | Stock fight.c one_hit 571-575: a dagger's backstab is 2 + level / 8 times the hit (8 at level 51); the port compared the class name "dagger" with 2 and always took 2 + level / 10 (7). Commit 2bda9e7, tests/gameplay/test_diff_skills.py. |
| 110.1, 242.1, 367.1, 776.1, 1069.1, 1201.1 | Harnessimp: stat char Pilfer | Timer: 1 | Timer: 0 | DIVERGENCE | Stock resets the idle timer only when input arrives (comm.c 736-738). Commit 4c7439a. |
