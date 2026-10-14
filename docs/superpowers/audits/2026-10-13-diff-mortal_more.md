# Differential run: `mortal_more`

| | |
|---|---|
| Scenario | `mortal_more` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 5fe6797 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 8 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 10 |
| Steps | 394, 625 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Pilgrim | 13 / 13 |  | telnet |
| 7 | Pilgrim: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Rival | 17 / 17 |  | telnet |
| 9 | Rival: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Quester | 13 / 13 |  | telnet |
| 11 | Quester: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: rngseed 312000 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Pilgrim: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: transfer Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Rival: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: transfer Rival | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Quester: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: transfer Quester | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: advance Rival 30 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 92 / 92 | same |
| 24 | Harnessimp: rngseed 312001 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Pilgrim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Pilgrim: remove banner | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Pilgrim: remove vest | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Pilgrim: remove dagger | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Pilgrim: remove shield | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Pilgrim: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Pilgrim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Pilgrim: outfit | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Pilgrim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Pilgrim: outfit | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Pilgrim: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Pilgrim: remove dagger | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Pilgrim: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: set skill Pilgrim sword 100 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Pilgrim: outfit | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Pilgrim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Pilgrim: remove sword | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Pilgrim: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Pilgrim: remove shield | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Pilgrim: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: set obj small v4 32 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: give small Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Pilgrim: wield small | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Pilgrim: outfit | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Pilgrim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Pilgrim: remove small | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Pilgrim: drop small | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Pilgrim: outfit | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Pilgrim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: advance Pilgrim 6 | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Pilgrim: outfit | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: stat char Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 77 / 77 | same |
| 63 | Harnessimp: rngseed 312002 | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: set char beggar level 5 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Quester: murder beggar | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: advance Pilgrim 20 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: restore Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Pilgrim: murde beggar | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Pilgrim: murder | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Pilgrim: murder nobody | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Pilgrim: murder pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Pilgrim: murder beggar | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Pilgrim: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 78 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 97 / 97 | same |
| 79 | Harnessimp: force beggar kill Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Pilgrim: murder beggar | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: force beggar kill Rival | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Pilgrim: murder beggar | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 117 / 117 | same |
| 86 | Pilgrim: murder Rival | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: guild Pilgrim rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 88 | Harnessimp: guild Rival rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 89 | Pilgrim: murder Rival | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Pilgrim: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 92 | Harnessimp: stat char Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: pardon Pilgrim killer | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: restore Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: restore Rival | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 164 / 164 | same |
| 98 | Harnessimp: rngseed 312003 | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: set char beggar level 20 | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Pilgrim: consider | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Pilgrim: consider nobody | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Pilgrim: consider self | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: set char beggar level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: set char beggar level 11 | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: set char beggar level 15 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: set char beggar level 16 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: set char beggar level 18 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: set char beggar level 19 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: set char beggar level 21 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: set char beggar level 22 | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: set char beggar level 24 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: set char beggar level 25 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: set char beggar level 29 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: set char beggar level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Pilgrim: consider beggar | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: load mob 9500 | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Pilgrim: consider guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: purge guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: advance Quester 22 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Quester: consider Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Pilgrim: consider Quester | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: guild Quester rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 138 | Pilgrim: consider Quester | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Pilgrim: consider Rival | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Rival: consider Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Quester: consider Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: guild Quester none | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 132 / 132 | same |
| 144 | Harnessimp: rngseed 312004 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Pilgrim: gain list | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: load mob 9500 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Pilgrim: gain | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Pilgrim: gain list | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Rival: gain list | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: set char Pilgrim practice 5 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Pilgrim: gain convert | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: set char Pilgrim practice 25 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Pilgrim: gain convert | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: set char Pilgrim train 1 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Pilgrim: gain points | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: set char Pilgrim train 2 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Pilgrim: gain points | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: set char Rival train 3 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Rival: gain points | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: stat char Rival | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Pilgrim: gain thief default | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Pilgrim: gain enchantment | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Pilgrim: gain weather | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Pilgrim: gain fireball | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Pilgrim: gain backstab | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Pilgrim: gain bash | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Pilgrim: gain lore | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: set char Pilgrim train 20 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Pilgrim: gain weather | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Pilgrim: gain lore | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Pilgrim: gain rom basics | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Pilgrim: gain frobnicate | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Pilgrim: gain list | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: stat char Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: purge guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 48 / 48 | same |
| 177 | Harnessimp: rngseed 312005 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: give bread Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: give bread Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: give bread Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Pilgrim: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Pilgrim: look | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Pilgrim: combine | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Pilgrim: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Pilgrim: look | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Pilgrim: combine | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Pilgrim: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Pilgrim: compact | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Pilgrim: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Pilgrim: look | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Pilgrim: compact | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Pilgrim: look | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Pilgrim: drop all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 35 / 35 | same |
| 203 | Harnessimp: rngseed 312006 | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: guild Pilgrim none | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: set skill Rival summon 100 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: transfer Pilgrim 1 | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Pilgrim: nosummon | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Rival: cast summon Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Rival: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 210 | Pilgrim: nosummon | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Rival: cast summon Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Rival: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 213 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 38 / 38 | same |
| 214 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: give bread Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Pilgrim: noloot | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: slay Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Rival: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Rival: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Pilgrim: noloot | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Rival: get bread corpse | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Pilgrim: noloot | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Rival: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Rival: get corpse | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 137 / 137 | same |
| 226 | Harnessimp: transfer Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Pilgrim: stand | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Pilgrim: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Pilgrim: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Pilgrim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Rival: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: restore Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: restore Rival | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: guild Pilgrim rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 236 | Harnessimp: stat char Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 228 / 228 | same |
| 238 | Harnessimp: rngseed 312007 | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Pilgrim: rent | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Pilgrim: alia | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Pilgrim: alia lk look | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Pilgrim: alias | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Pilgrim: delet | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Pilgrim: qui | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Pilgrim: qui | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Pilgrim: go north | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Pilgrim: 'Hello from Limbo. | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Pilgrim: ' | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 250 | Harnessimp: rngseed 312008 | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: set char beggar level 5 | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: set skill Pilgrim backstab 100 | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Pilgrim: bs | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Pilgrim: bs pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: set char beggar hp 30 | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Pilgrim: bs beggar | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Pilgrim: bs beggar | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Pilgrim: wait_out | 24 (prompt) / 24 (prompt) |  | same |
| 266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 274 / 274 | same |
| 267 | Harnessimp: force beggar kill Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Pilgrim: bs beggar | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 285 / 285 | same |
| 271 | Pilgrim: hit | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Pilgrim: hit pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Pilgrim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Pilgrim: hit beggar | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Pilgrim: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 278 | Harnessimp: restore Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 387 / 387 | same |
| 281 | Harnessimp: rngseed 312009 | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Pilgrim: areas | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Pilgrim: areas all | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Pilgrim: socials | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Pilgrim: show | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Pilgrim: score | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Pilgrim: show | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Pilgrim: brief | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Pilgrim: look | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Pilgrim: brief | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Pilgrim: look | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Pilgrim: info | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Pilgrim: info all | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Pilgrim: info weather | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Pilgrim: info frobnicate | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: load obj 3022 | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: give cap Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: give small Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: give long Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: give bread Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: give bread Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Pilgrim: read | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Pilgrim: read cap | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Pilgrim: read frobnicate | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Pilgrim: compare | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Pilgrim: compare frobnicate | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Pilgrim: compare cap frobnicate | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Pilgrim: compare cap | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Pilgrim: compare long | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Pilgrim: compare small | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Pilgrim: compare long small | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Pilgrim: compare small long | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Pilgrim: compare small small | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Pilgrim: compare cap long | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Pilgrim: compare cap vest | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Pilgrim: compare bread 2.bread | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Pilgrim: wear cap | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: give cap Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Pilgrim: compare cap | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Pilgrim: drop cap | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: set obj cap v0 10 | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: give cap Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Pilgrim: compare cap | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Pilgrim: remove cap | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Pilgrim: drop all.cap | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Pilgrim: drop all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Pilgrim: drop long | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Pilgrim: drop small | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 269 / 269 | same |
| 338 | Harnessimp: rngseed 312010 | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Pilgrim: heal | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: load mob 3012 | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: set char Pilgrim gold 0 | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: set char Pilgrim silver 0 | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: set char Pilgrim hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Pilgrim: heal | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Pilgrim: heal frobnicate | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Pilgrim: heal light | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: set char Pilgrim gold 200 | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Pilgrim: heal light | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Pilgrim: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 350 | Pilgrim: heal mana | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Pilgrim: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 352 | Pilgrim: heal refresh | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Pilgrim: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 354 | Harnessimp: purge healer | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: stat char Pilgrim | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 337 / 337 | same |
| 357 | Harnessimp: rngseed 312011 | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Pilgrim: count | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Pilgrim: count | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Quester: quit | 1 (closed) / 1 (closed) |  | same |
| 363 | Pilgrim: count | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 365 | Harnessimp: rngseed 312012 | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Pilgrim: bug The beggar in Limbo never begs. | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Pilgrim: typo Teh beggar. | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Pilgrim: bug | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Pilgrim: typo | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: transfer Rival 1 | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Rival: bug A second line, from The Void. | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Rival: typo A second typo. | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: set char beggar level 5 | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: switch beggar | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: nosummon | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: stat mob beggar | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: switch beggar | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: nosummon | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: noloot | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: gain list | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: outfit | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: info | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: bug A bug from a mob. | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: typo A typo from a mob. | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: stat mob beggar | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 392 | files: bugs.txt (port bug.txt) typos.txt (port typo.txt) | 0 / 0 |  | same |
| 393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 195 / 195 | same |
| 394 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Pilgrim`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Pilgrim: stock WILL ECHO after 'Give me a password for Pilgrim: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Pilgrim: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim has entered the game.

<<20>>
```

</details>

#### Pilgrim

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Pilgrim (Y/N)? New character.
Give me a password for Pilgrim:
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

### Step 7: `Pilgrim: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Rival`

Passes: stock 17, port 17 (ran 17).

Telnet differs for Rival: stock WILL ECHO after 'Give me a password for Rival: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Rival: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival has entered the game.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival has entered the game.

<<20>>
```

</details>

#### Rival

Same on both (77 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Rival (Y/N)? New character.
Give me a password for Rival:
Please retype password:
The following races are available:
  human elf dwarf giant
What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior]:
You may be good, neutral, or evil.
Which alignment (G/N/E)?
Do you wish to customize this character?
Customization takes time, but allows a wider range of skills and abilities.
Customize (Y/N)?
The following skills and groups are available to your chacter:
(this list may be seen again by typing list)
group              cp    group              cp    group              cp
cleric default     40    weaponsmaster      40    attack             5
benedictions       4     creation           4     curative           4
detection          3     harmful            3     healing            3
maladictions       5     protective         4     transportation     4
weather            4

skill              cp    skill              cp    skill              cp
axe                6     dagger             3     flail              3
polearm            6     shield block       4     spear              4
sword              6     whip               5     dodge              8
enhanced damage    9     hand to hand       5     kick               4
parry              8     second attack      8     fast healing       5
haggle             8     lore               6     meditation         5
peek               7     pick lock          8

Creation points: 0
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
weaponsmaster group added
Choice (add,drop,list,help)?
transportation group added
Choice (add,drop,list,help)?
healing group added
Choice (add,drop,list,help)?
Creation points: 47
Experience per level: 1350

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
Pilgrim the Pilferer is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Rival: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Quester`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Quester: stock WILL ECHO after 'Give me a password for Quester: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Quester: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Quester has entered the game.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Quester has entered the game.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Quester has entered the game.

<<20>>
```

</details>

#### Quester

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Quester (Y/N)? New character.
Give me a password for Quester:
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
Rival the Believer is here.
Pilgrim the Pilferer is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Quester: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quester

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `Harnessimp: rngseed 312000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 13: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 14: `Harnessimp: goto 2`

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

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 15: `Pilgrim: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 16: `Harnessimp: transfer Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilgrim arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilgrim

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

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim disappears in a mushroom cloud.

<<20>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 17: `Rival: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 18: `Harnessimp: transfer Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Rival arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival arrives from a puff of smoke.

<<20>>
```

</details>

#### Rival

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pilgrim the Pilferer is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 19: `Quester: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quester

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 20: `Harnessimp: transfer Quester`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Quester arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Quester arrives from a puff of smoke.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Quester arrives from a puff of smoke.

<<20>>
```

</details>

#### Quester

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Rival the Believer is here.
Pilgrim the Pilferer is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 21: `Harnessimp: advance Rival 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<20>>
```

</details>

### Step 22: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 23: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 92, port 92.
RNG trace: 52520 draws in 14065 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 24: `Harnessimp: rngseed 312001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 25: `Pilgrim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue dagger

<<20>>
```

</details>

### Step 26: `Pilgrim: remove banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a war banner.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a war banner.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a war banner.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a war banner.

<<20>>
```

</details>

### Step 27: `Pilgrim: remove vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue vest.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue vest.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue vest.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue vest.

<<20>>
```

</details>

### Step 28: `Pilgrim: remove dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue dagger.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue dagger.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue dagger.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue dagger.

<<20>>
```

</details>

### Step 29: `Pilgrim: remove shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue shield.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue shield.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue shield.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue shield.

<<20>>
```

</details>

### Step 30: `Pilgrim: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

Pilgrim drops a map of the city of Midgaard.
Pilgrim drops a sub issue shield.
A sub issue shield dissolves into smoke.
Pilgrim drops a sub issue dagger.
A sub issue dagger dissolves into smoke.
Pilgrim drops a sub issue vest.
A sub issue vest dissolves into smoke.
Pilgrim drops a war banner.

<<20>>
```

</details>

#### Pilgrim

Same on both (10 lines).

<details><summary>output</summary>

```text
You drop a map of the city of Midgaard.
You drop a sub issue shield.
A sub issue shield dissolves into smoke.
You drop a sub issue dagger.
A sub issue dagger dissolves into smoke.
You drop a sub issue vest.
A sub issue vest dissolves into smoke.
You drop a war banner.

<<20>>
```

</details>

#### Rival

Same on both (11 lines).

<details><summary>output</summary>

```text

Pilgrim drops a map of the city of Midgaard.
Pilgrim drops a sub issue shield.
A sub issue shield dissolves into smoke.
Pilgrim drops a sub issue dagger.
A sub issue dagger dissolves into smoke.
Pilgrim drops a sub issue vest.
A sub issue vest dissolves into smoke.
Pilgrim drops a war banner.

<<247>>
```

</details>

#### Quester

Same on both (11 lines).

<details><summary>output</summary>

```text

Pilgrim drops a map of the city of Midgaard.
Pilgrim drops a sub issue shield.
A sub issue shield dissolves into smoke.
Pilgrim drops a sub issue dagger.
A sub issue dagger dissolves into smoke.
Pilgrim drops a sub issue vest.
A sub issue vest dissolves into smoke.
Pilgrim drops a war banner.

<<20>>
```

</details>

### Step 31: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 32: `Pilgrim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You are using:
Nothing.

<<20>>
```

</details>

### Step 33: `Pilgrim: outfit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have been equipped by Mota.

<<20>>
```

</details>

### Step 34: `Pilgrim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue dagger

<<20>>
```

</details>

### Step 35: `Pilgrim: outfit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have been equipped by Mota.

<<20>>
```

</details>

### Step 36: `Pilgrim: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     Nothing.

<<20>>
```

</details>

### Step 37: `Pilgrim: remove dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue dagger.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue dagger.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue dagger.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue dagger.

<<20>>
```

</details>

### Step 38: `Pilgrim: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue dagger.
A sub issue dagger dissolves into smoke.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue dagger.
A sub issue dagger dissolves into smoke.

<<20>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue dagger.
A sub issue dagger dissolves into smoke.

<<247>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue dagger.
A sub issue dagger dissolves into smoke.

<<20>>
```

</details>

### Step 39: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 40: `Harnessimp: set skill Pilgrim sword 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 41: `Pilgrim: outfit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have been equipped by Mota.

<<20>>
```

</details>

### Step 42: `Pilgrim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<20>>
```

</details>

### Step 43: `Pilgrim: remove sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue sword.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue sword.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue sword.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue sword.

<<20>>
```

</details>

### Step 44: `Pilgrim: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue sword.
A sub issue sword dissolves into smoke.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue sword.
A sub issue sword dissolves into smoke.

<<20>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue sword.
A sub issue sword dissolves into smoke.

<<247>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue sword.
A sub issue sword dissolves into smoke.

<<20>>
```

</details>

### Step 45: `Pilgrim: remove shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue shield.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue shield.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue shield.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a sub issue shield.

<<20>>
```

</details>

### Step 46: `Pilgrim: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue shield.
A sub issue shield dissolves into smoke.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue shield.
A sub issue shield dissolves into smoke.

<<20>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue shield.
A sub issue shield dissolves into smoke.

<<247>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a sub issue shield.
A sub issue shield dissolves into smoke.

<<20>>
```

</details>

### Step 47: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 48: `Harnessimp: load obj 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<20>>
```

</details>

### Step 49: `Harnessimp: set obj small v4 32`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 50: `Harnessimp: give small Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small sword to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small sword.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to Pilgrim.

<<20>>
```

</details>

### Step 51: `Pilgrim: wield small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilgrim wields a small sword.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You wield a small sword.
A small sword feels like a part of you!

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim wields a small sword.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim wields a small sword.

<<20>>
```

</details>

### Step 52: `Pilgrim: outfit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have been equipped by Mota.

<<20>>
```

</details>

### Step 53: `Pilgrim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (6 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a small sword

<<20>>
```

</details>

### Step 54: `Pilgrim: remove small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a small sword.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a small sword.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a small sword.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a small sword.

<<20>>
```

</details>

### Step 55: `Pilgrim: drop small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a small sword.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small sword.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a small sword.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a small sword.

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

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 57: `Pilgrim: outfit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have been equipped by Mota.

<<20>>
```

</details>

### Step 58: `Pilgrim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<20>>
```

</details>

### Step 59: `Harnessimp: advance Pilgrim 6`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pilgrim

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 6.

<<20>>
```

</details>

### Step 60: `Pilgrim: outfit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Find it yourself!

<<20>>
```

</details>

### Step 61: `Harnessimp: stat char Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilgrim
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 20/69  Mana: 100/110  Move: 100/130  Practices: 10
Lv: 6  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 6000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 4  Carry weight: 13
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

### Step 62: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 77, port 77.
RNG trace: 77 draws in 71 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 63: `Harnessimp: rngseed 312002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 64: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

### Step 65: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 66: `Harnessimp: set char beggar level 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 67: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 68: `Quester: murder beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quester

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 69: `Harnessimp: advance Pilgrim 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pilgrim

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 20.

<<20>>
```

</details>

### Step 70: `Harnessimp: restore Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 71: `Pilgrim: murde beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
If you want to MURDER, spell it out.

<<186>>
```

</details>

### Step 72: `Pilgrim: murder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Murder whom?

<<186>>
```

</details>

### Step 73: `Pilgrim: murder nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<186>>
```

</details>

### Step 74: `Pilgrim: murder pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Suicide is a mortal sin.

<<186>>
```

</details>

### Step 75: `Pilgrim: murder beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's slash scratches the beggar.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash scratches the beggar.
The beggar has a few scratches.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's slash scratches the beggar.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's slash scratches the beggar.

<<20>>
```

</details>

### Step 76: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 77: `Pilgrim: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 78: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 97, port 97.
RNG trace: 97 draws in 91 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 79: `Harnessimp: force beggar kill Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
The beggar has a few scratches.

<<186>>
```

</details>

### Step 80: `Pilgrim: murder beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You do the best you can!
The beggar has a few scratches.

<<186>>
```

</details>

### Step 81: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 82: `Harnessimp: force beggar kill Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar has a few scratches.

<<247>>
```

</details>

### Step 83: `Pilgrim: murder beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Kill stealing is not permitted.

<<186>>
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

### Step 85: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 117, port 117.
RNG trace: 20 draws in 15 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 86: `Pilgrim: murder Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Join a clan if you want to kill players.

<<186>>
```

</details>

### Step 87: `Harnessimp: guild Pilgrim rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 87.1 (Pilgrim): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Pilgrim

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;186&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 87.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<186>>␠
```

### Step 88: `Harnessimp: guild Rival rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 88.1 (Rival): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Rival

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;247&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 88.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<247>>␠
```

### Step 89: `Pilgrim: murder Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Rival yells 'Help!  I am being attacked by Pilgrim!'
Pilgrim's slash scratches Rival.
Rival's pound scratches Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (8 lines).

<details><summary>output</summary>

```text
Rival yells 'Help!  I am being attacked by Pilgrim!'
*** You are now a KILLER!! ***
Your slash scratches Rival.
Rival's pound scratches you.
Rival dodges your attack.
Rival has a few scratches.

<<184>>
```

</details>

#### Rival

Same on both (8 lines).

<details><summary>output</summary>

```text

You yell 'Help!  I am being attacked by Pilgrim!'
Pilgrim's slash scratches you.
Your pound scratches Pilgrim.
You dodge Pilgrim's attack.
Pilgrim has a few scratches.

<<243>>
```

</details>

#### Quester

Same on both (6 lines).

<details><summary>output</summary>

```text

Rival yells 'Help!  I am being attacked by Pilgrim!'
Pilgrim's slash scratches Rival.
Rival's pound scratches Pilgrim.

<<20>>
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

### Step 91: `Pilgrim: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<184>>
```

</details>

### Step 92: `Harnessimp: stat char Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilgrim
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 184/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 4  Carry weight: 13
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon killer
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 93: `Harnessimp: pardon Pilgrim killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Killer flag removed.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

You are no longer a KILLER.

<<184>>
```

</details>

### Step 94: `Harnessimp: restore Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 95: `Harnessimp: restore Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<247>>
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

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 97: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 164, port 164.
RNG trace: 47 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 98: `Harnessimp: rngseed 312003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 99: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

### Step 100: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 101: `Harnessimp: set char beggar level 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 102: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 103: `Pilgrim: consider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Consider killing whom?

<<186>>
```

</details>

### Step 104: `Pilgrim: consider nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
They're not here.

<<186>>
```

</details>

### Step 105: `Pilgrim: consider self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The perfect match!

<<186>>
```

</details>

### Step 106: `Harnessimp: set char beggar level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 107: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You can kill the beggar naked and weaponless.

<<186>>
```

</details>

### Step 108: `Harnessimp: set char beggar level 11`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 109: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar is no match for you.

<<186>>
```

</details>

### Step 110: `Harnessimp: set char beggar level 15`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 111: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar is no match for you.

<<186>>
```

</details>

### Step 112: `Harnessimp: set char beggar level 16`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 113: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar looks like an easy kill.

<<186>>
```

</details>

### Step 114: `Harnessimp: set char beggar level 18`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 115: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar looks like an easy kill.

<<186>>
```

</details>

### Step 116: `Harnessimp: set char beggar level 19`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 117: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The perfect match!

<<186>>
```

</details>

### Step 118: `Harnessimp: set char beggar level 21`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 119: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The perfect match!

<<186>>
```

</details>

### Step 120: `Harnessimp: set char beggar level 22`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 121: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar says 'Do you feel lucky, punk?'.

<<186>>
```

</details>

### Step 122: `Harnessimp: set char beggar level 24`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 123: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar says 'Do you feel lucky, punk?'.

<<186>>
```

</details>

### Step 124: `Harnessimp: set char beggar level 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 125: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar laughs at you mercilessly.

<<186>>
```

</details>

### Step 126: `Harnessimp: set char beggar level 29`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 127: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar laughs at you mercilessly.

<<186>>
```

</details>

### Step 128: `Harnessimp: set char beggar level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 129: `Pilgrim: consider beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Death will thank you for your gift.

<<186>>
```

</details>

### Step 130: `Harnessimp: load mob 9500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the guildmaster!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the guildmaster!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the guildmaster!

<<20>>
```

</details>

### Step 131: `Pilgrim: consider guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
I don't think Mota would approve.
Don't even think about it.

<<186>>
```

</details>

### Step 132: `Harnessimp: purge guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the guildmaster.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the guildmaster.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the guildmaster.

<<20>>
```

</details>

### Step 133: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 134: `Harnessimp: advance Quester 22`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 22.

<<20>>
```

</details>

### Step 135: `Quester: consider Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text
Join a clan if you want to kill players.
Don't even think about it.

<<20>>
```

</details>

### Step 136: `Pilgrim: consider Quester`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
They aren't in a clan, leave them alone.
Don't even think about it.

<<186>>
```

</details>

### Step 137: `Harnessimp: guild Quester rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 137.1 (Quester): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Quester

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;20&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 137.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<20>>␠
```

### Step 138: `Pilgrim: consider Quester`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Quester says 'Do you feel lucky, punk?'.

<<186>>
```

</details>

### Step 139: `Pilgrim: consider Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Death will thank you for your gift.

<<186>>
```

</details>

### Step 140: `Rival: consider Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text
Pick on someone your own size.
Don't even think about it.

<<247>>
```

</details>

### Step 141: `Quester: consider Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quester

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilgrim looks like an easy kill.

<<20>>
```

</details>

### Step 142: `Harnessimp: guild Quester none`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now clanless.

<<20>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

You are now a member of no clan!

<<20>>
```

</details>

### Step 143: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 132, port 132.
RNG trace: 132 draws in 121 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 144: `Harnessimp: rngseed 312004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 145: `Pilgrim: gain list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<186>>
```

</details>

### Step 146: `Harnessimp: load mob 9500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the guildmaster!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the guildmaster!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the guildmaster!

<<20>>
```

</details>

### Step 147: `Pilgrim: gain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster says 'Pardon me?'

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster says 'Pardon me?'

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

The guildmaster says 'Pardon me?'

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

The guildmaster says 'Pardon me?'

<<20>>
```

</details>

### Step 148: `Pilgrim: gain list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (15 lines).

<details><summary>output</summary>

```text
group              cost  group              cost  group              cost
weaponsmaster      40    beguiling          6     combat             10
creation           8     detection          6     enhancement        9
illusion           7     maladictions       9     protective         7
transportation     8     weather            8

skill              cost  skill              cost  skill              cost
axe                5     flail              6     polearm            6
shield block       6     spear              4     whip               5
dirt kicking       4     enhanced damage    5     envenom            4
hand to hand       6     kick               6     parry              6
third attack       10    fast healing       6     haggle             3
lore               4     meditation         8

<<186>>
```

</details>

### Step 149: `Rival: gain list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (14 lines).

<details><summary>output</summary>

```text
group              cost  group              cost  group              cost
cleric default     40    attack             5     benedictions       4
creation           4     curative           4     detection          3
harmful            3     maladictions       5     protective         4
weather            4

skill              cost  skill              cost  skill              cost
shield block       4     dodge              8     enhanced damage    9
hand to hand       5     kick               4     parry              8
second attack      8     fast healing       5     haggle             8
lore               6     meditation         5     peek               7
pick lock          8

<<247>>
```

</details>

### Step 150: `Harnessimp: set char Pilgrim practice 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 151: `Pilgrim: gain convert`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'You are not yet ready.'

<<186>>
```

</details>

### Step 152: `Harnessimp: set char Pilgrim practice 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Pilgrim: gain convert`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster helps you apply your practice to training

<<186>>
```

</details>

### Step 154: `Harnessimp: set char Pilgrim train 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 155: `Pilgrim: gain points`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'You are not yet ready.'

<<186>>
```

</details>

### Step 156: `Harnessimp: set char Pilgrim train 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 157: `Pilgrim: gain points`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'There would be no point in that.'

<<186>>
```

</details>

### Step 158: `Harnessimp: set char Rival train 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 159: `Rival: gain points`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster trains you, and you feel more at ease with your skills.

<<247>>
```

</details>

### Step 160: `Harnessimp: stat char Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Rival
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 16(16)  Dex: 13(13)  Con: 13(13)
Hp: 247/247  Mana: 230/230  Move: 274/274  Practices: 63
Lv: 30  Class: cleric  Align: 0  Gold: 0  Silver: 0  Exp: 39000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 17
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

### Step 161: `Pilgrim: gain thief default`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'You already know that group!'

<<186>>
```

</details>

### Step 162: `Pilgrim: gain enchantment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'That group is beyond your powers.'

<<186>>
```

</details>

### Step 163: `Pilgrim: gain weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'You are not yet ready for that group.'

<<186>>
```

</details>

### Step 164: `Pilgrim: gain fireball`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'You must learn the full group.'

<<186>>
```

</details>

### Step 165: `Pilgrim: gain backstab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'You already know that skill!'

<<186>>
```

</details>

### Step 166: `Pilgrim: gain bash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'That skill is beyond your powers.'

<<186>>
```

</details>

### Step 167: `Pilgrim: gain lore`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'You are not yet ready for that skill.'

<<186>>
```

</details>

### Step 168: `Harnessimp: set char Pilgrim train 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 169: `Pilgrim: gain weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster trains you in the art of weather

<<186>>
```

</details>

### Step 170: `Pilgrim: gain lore`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster trains you in the art of lore

<<186>>
```

</details>

### Step 171: `Pilgrim: gain rom basics`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'I do not understand...'

<<186>>
```

</details>

### Step 172: `Pilgrim: gain frobnicate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The guildmaster tells you 'I do not understand...'

<<186>>
```

</details>

### Step 173: `Pilgrim: gain list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (15 lines).

<details><summary>output</summary>

```text
group              cost  group              cost  group              cost
weaponsmaster      40    beguiling          6     combat             10
creation           8     detection          6     enhancement        9
illusion           7     maladictions       9     protective         7
transportation     8

skill              cost  skill              cost  skill              cost
axe                5     flail              6     polearm            6
shield block       6     spear              4     whip               5
dirt kicking       4     enhanced damage    5     envenom            4
hand to hand       6     kick               6     parry              6
third attack       10    fast healing       6     haggle             3
meditation         8

<<186>>
```

</details>

### Step 174: `Harnessimp: stat char Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilgrim
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 15
Lv: 20  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 4  Carry weight: 13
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

### Step 175: `Harnessimp: purge guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the guildmaster.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the guildmaster.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the guildmaster.

<<26>>
```

</details>

### Step 176: `Harnessimp: rngstat`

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

### Step 177: `Harnessimp: rngseed 312005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 178: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 179: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 180: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 181: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 182: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 183: `Harnessimp: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<26>>
```

</details>

### Step 184: `Harnessimp: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<26>>
```

</details>

### Step 185: `Harnessimp: give bread Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<26>>
```

</details>

### Step 186: `Harnessimp: give bread Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<26>>
```

</details>

### Step 187: `Harnessimp: give bread Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<26>>
```

</details>

### Step 188: `Pilgrim: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
( 3) a bread

<<186>>
```

</details>

### Step 189: `Pilgrim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
( 2) A loaf of bread is here. It doesn't look too stale.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 190: `Pilgrim: combine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Long inventory selected.

<<186>>
```

</details>

### Step 191: `Pilgrim: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (6 lines).

<details><summary>output</summary>

```text
You are carrying:
a bread
a bread
a bread

<<186>>
```

</details>

### Step 192: `Pilgrim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (12 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
A loaf of bread is here. It doesn't look too stale.
A loaf of bread is here. It doesn't look too stale.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 193: `Pilgrim: combine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Combined inventory selected.

<<186>>
```

</details>

### Step 194: `Pilgrim: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
( 3) a bread

<<186>>
```

</details>

### Step 195: `Pilgrim: compact`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text
Compact mode set.
<<186>>
```

</details>

### Step 196: `Pilgrim: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You are carrying:
( 3) a bread
<<186>>
```

</details>

### Step 197: `Pilgrim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
( 2) A loaf of bread is here. It doesn't look too stale.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.
<<186>>
```

</details>

### Step 198: `Pilgrim: compact`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Compact mode removed.

<<186>>
```

</details>

### Step 199: `Pilgrim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
( 2) A loaf of bread is here. It doesn't look too stale.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 200: `Pilgrim: drop all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pilgrim drops a bread.
Pilgrim drops a bread.
Pilgrim drops a bread.

<<20>>
```

</details>

#### Pilgrim

Same on both (5 lines).

<details><summary>output</summary>

```text
You drop a bread.
You drop a bread.
You drop a bread.

<<186>>
```

</details>

#### Rival

Same on both (6 lines).

<details><summary>output</summary>

```text

Pilgrim drops a bread.
Pilgrim drops a bread.
Pilgrim drops a bread.

<<247>>
```

</details>

#### Quester

Same on both (6 lines).

<details><summary>output</summary>

```text

Pilgrim drops a bread.
Pilgrim drops a bread.
Pilgrim drops a bread.

<<26>>
```

</details>

### Step 201: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<26>>
```

</details>

### Step 202: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 35, port 35.
RNG trace: 35 draws in 35 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 203: `Harnessimp: rngseed 312006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 204: `Harnessimp: guild Pilgrim none`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now clanless.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

You are now a member of no clan!

<<186>>
```

</details>

### Step 205: `Harnessimp: set skill Rival summon 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 206: `Harnessimp: transfer Pilgrim 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilgrim disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Void
  You are floating in nothing.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim disappears in a mushroom cloud.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim disappears in a mushroom cloud.

<<26>>
```

</details>

### Step 207: `Pilgrim: nosummon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You are no longer immune to summon.

<<186>>
```

</details>

### Step 208: `Rival: cast summon Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Rival utters the words, 'gjwwai'.
Pilgrim arrives suddenly.

<<20>>
```

</details>

#### Pilgrim

Same on both (11 lines).

<details><summary>output</summary>

```text
Rival has summoned you!
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilgrim arrives suddenly.

<<247>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

Rival utters the words, 'gjwwai'.
Pilgrim arrives suddenly.

<<26>>
```

</details>

### Step 209: `Rival: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Rival

Same on both (2 lines).

<details><summary>output</summary>

```text

<<247>>
```

</details>

### Step 210: `Pilgrim: nosummon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You are now immune to summoning.

<<186>>
```

</details>

### Step 211: `Rival: cast summon Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival utters the words, 'gjwwai'.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Rival utters the words, 'gjwwai'.

<<186>>
```

</details>

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival utters the words, 'gjwwai'.

<<26>>
```

</details>

### Step 212: `Rival: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Rival

Same on both (2 lines).

<details><summary>output</summary>

```text

<<247>>
```

</details>

### Step 213: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 38, port 38.
RNG trace: 38 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 214: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 215: `Harnessimp: give bread Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<26>>
```

</details>

### Step 216: `Pilgrim: noloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Your corpse may now be looted.

<<186>>
```

</details>

### Step 217: `Harnessimp: slay Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You slay him in cold blood!
Pilgrim hits the ground ... DEAD.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slays you in cold blood!

<<186>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays Pilgrim in cold blood!
Pilgrim hits the ground ... DEAD.

<<247>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays Pilgrim in cold blood!
Pilgrim hits the ground ... DEAD.

<<26>>
```

</details>

### Step 218: `Rival: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Pilgrim holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a bread

<<247>>
```

</details>

### Step 219: `Rival: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<247>>
```

</details>

### Step 220: `Pilgrim: noloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Your corpse may now be looted.

<<186>>
```

</details>

### Step 221: `Rival: get bread corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival gets a bread from the corpse of Pilgrim.

<<20>>
```

</details>

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bread from the corpse of Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival gets a bread from the corpse of Pilgrim.

<<26>>
```

</details>

### Step 222: `Pilgrim: noloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Your corpse is now safe from thieves.

<<186>>
```

</details>

### Step 223: `Rival: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<247>>
```

</details>

### Step 224: `Rival: get corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
Corpse looting is not permitted.

<<247>>
```

</details>

### Step 225: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 137, port 137.
RNG trace: 99 draws in 81 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 226: `Harnessimp: transfer Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pilgrim arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Pilgrim is lying here.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim arrives from a puff of smoke.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim arrives from a puff of smoke.

<<26>>
```

</details>

### Step 227: `Pilgrim: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilgrim stands up.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand up.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stands up.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stands up.

<<26>>
```

</details>

### Step 228: `Pilgrim: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilgrim gets a war banner from the corpse of Pilgrim.
Pilgrim gets a sub issue vest from the corpse of Pilgrim.
Pilgrim gets a sub issue sword from the corpse of Pilgrim.
Pilgrim gets a sub issue shield from the corpse of Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (6 lines).

<details><summary>output</summary>

```text
You get a war banner from the corpse of Pilgrim.
You get a sub issue vest from the corpse of Pilgrim.
You get a sub issue sword from the corpse of Pilgrim.
You get a sub issue shield from the corpse of Pilgrim.

<<186>>
```

</details>

#### Rival

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilgrim gets a war banner from the corpse of Pilgrim.
Pilgrim gets a sub issue vest from the corpse of Pilgrim.
Pilgrim gets a sub issue sword from the corpse of Pilgrim.
Pilgrim gets a sub issue shield from the corpse of Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilgrim gets a war banner from the corpse of Pilgrim.
Pilgrim gets a sub issue vest from the corpse of Pilgrim.
Pilgrim gets a sub issue sword from the corpse of Pilgrim.
Pilgrim gets a sub issue shield from the corpse of Pilgrim.

<<26>>
```

</details>

### Step 229: `Pilgrim: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilgrim wears a sub issue shield as a shield.
Pilgrim wields a sub issue sword.
Pilgrim wears a sub issue vest on his torso.
Pilgrim lights a war banner and holds it.

<<20>>
```

</details>

#### Pilgrim

Same on both (7 lines).

<details><summary>output</summary>

```text
You wear a sub issue shield as a shield.
You wield a sub issue sword.
A sub issue sword feels like a part of you!
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<186>>
```

</details>

#### Rival

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilgrim wears a sub issue shield as a shield.
Pilgrim wields a sub issue sword.
Pilgrim wears a sub issue vest on his torso.
Pilgrim lights a war banner and holds it.

<<247>>
```

</details>

#### Quester

Same on both (7 lines).

<details><summary>output</summary>

```text

Pilgrim wears a sub issue shield as a shield.
Pilgrim wields a sub issue sword.
Pilgrim wears a sub issue vest on his torso.
Pilgrim lights a war banner and holds it.

<<26>>
```

</details>

### Step 230: `Pilgrim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<186>>
```

</details>

### Step 231: `Rival: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival drops a bread.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Rival drops a bread.

<<186>>
```

</details>

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival drops a bread.

<<26>>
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

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<26>>
```

</details>

### Step 233: `Harnessimp: restore Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 234: `Harnessimp: restore Rival`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<247>>
```

</details>

### Step 235: `Harnessimp: guild Pilgrim rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 235.1 (Pilgrim): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Pilgrim

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;186&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 235.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<186>>␠
```

### Step 236: `Harnessimp: stat char Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilgrim
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 15
Lv: 20  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 4  Carry weight: 13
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

### Step 237: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 228, port 228.
RNG trace: 91 draws in 74 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 238: `Harnessimp: rngseed 312007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 239: `Pilgrim: rent`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
There is no rent here.  Just save and quit.

<<186>>
```

</details>

### Step 240: `Pilgrim: alia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
I'm sorry, alias must be entered in full.

<<186>>
```

</details>

### Step 241: `Pilgrim: alia lk look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
I'm sorry, alias must be entered in full.

<<186>>
```

</details>

### Step 242: `Pilgrim: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<186>>
```

</details>

### Step 243: `Pilgrim: delet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You must type the full command to delete yourself.

<<186>>
```

</details>

### Step 244: `Pilgrim: qui`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
From now on, you will only hear says and emotes.

<<186>>
```

</details>

### Step 245: `Pilgrim: qui`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Quiet mode removed.

<<186>>
```

</details>

### Step 246: `Pilgrim: go north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim gossips 'north'

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'north'

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim gossips 'north'

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim gossips 'north'

<<26>>
```

</details>

### Step 247: `Pilgrim: 'Hello from Limbo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim says 'Hello from Limbo.'

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Hello from Limbo.'

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim says 'Hello from Limbo.'

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim says 'Hello from Limbo.'

<<26>>
```

</details>

### Step 248: `Pilgrim: '`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Say what?

<<186>>
```

</details>

### Step 249: `Harnessimp: rngstat`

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

### Step 250: `Harnessimp: rngseed 312008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 251: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<26>>
```

</details>

### Step 252: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 253: `Harnessimp: set char beggar level 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 254: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 255: `Harnessimp: set skill Pilgrim backstab 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 256: `Pilgrim: bs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Backstab whom?

<<186>>
```

</details>

### Step 257: `Pilgrim: bs pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
How can you sneak up on yourself?

<<186>>
```

</details>

### Step 258: `Harnessimp: set char beggar hp 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 260: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 261: `Pilgrim: bs beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar is hurt and suspicious ... you can't sneak up.

<<186>>
```

</details>

### Step 262: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 263: `Pilgrim: bs beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pilgrim's backstab decimates the beggar!

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
Your backstab decimates the beggar!
The beggar has a few scratches.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's backstab decimates the beggar!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's backstab decimates the beggar!

<<26>>
```

</details>

### Step 264: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 265: `Pilgrim: wait_out`

Passes: stock 24 (prompt), port 24 (prompt) (ran 24).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 274, port 274.
RNG trace: 274 draws in 230 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 267: `Harnessimp: force beggar kill Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating misses Pilgrim.
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
The beggar has a few scratches.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Pilgrim.

<<26>>
```

</details>

### Step 268: `Pilgrim: bs beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You're facing the wrong end.
The beggar has a few scratches.

<<186>>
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
RNG calls stock 285, port 285.
RNG trace: 11 draws in 8 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 271: `Pilgrim: hit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Kill whom?

<<186>>
```

</details>

### Step 272: `Pilgrim: hit pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You hit yourself.  Ouch!

<<186>>
```

</details>

### Step 273: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 274: `Pilgrim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 275: `Pilgrim: hit beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's slash scratches the beggar.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash scratches the beggar.
The beggar has a few scratches.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's slash scratches the beggar.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim's slash scratches the beggar.

<<26>>
```

</details>

### Step 276: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 277: `Pilgrim: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 278: `Harnessimp: restore Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 279: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<26>>
```

</details>

### Step 280: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 387, port 387.
RNG trace: 187 draws in 160 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 281: `Harnessimp: rngseed 312009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 282: `Pilgrim: areas`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (26 lines).

<details><summary>output</summary>

```text
{51 60} ROM     Immortal Zone          {10 30} Skylar  High Tower of Sorcery
{ 5 35} Hatchet New Ofcol              { 5 15} Raff    Dangerous Neighborhood
{ 5 35} Poohb   The Shire              {None } Diku    Limbo
{ All } Diku    Midgaard               { 5 35} Chris   The Keep of Mahn-Tor
{ 1 20} Copper  Plains of the North    {15 25} Generic Old Marsh
{ 5 10} Diku    Haon Dor               { 5 35} Glop    Mega-City One
{ 5 10} Copper  In the Air             { 5 15} Copper  Miden'nir
{ 5 20} Mahatma Arachnos               { 1 30} Kahn    Old Thalos
{10 35} Andersen Astral/Githyanki      { 5 15} PinkF   Mob Factory
{ 5 30} Raff    Elemental Canyon       { 5 15} Alfa    Moria
{10 20} Raff    Dwarven Catacombs      {10 35} Conner  New Thalos
{15 25} Copper  Chapel Catacombs       {30 35} Fstall  Nirvana
{ 1  5} Sandman Dwarven Day Care       { All } Alfa    Ofcol
{ 5 30} Wench   Dragon Tower           { 5 50} Generic Olympus
{ 1  5} Furey   Machine Dreams         { 5-50} Andersen The Great Pyramid
{15 25} Drkside Drow City              {31 35} Quifael Quifael's Area
{10 25} Drkside Thalos                 { 5 30} Diku    Sewer
{10 25} Anon    Dwarven Kingdom        {20 30} Diku    Redferne's Residence
{15 25} Dylan   Dylan's Area           { 1  5} Hatchet Mud School
{10 20} Anon    Sands of Sorrow        { 1 10} Generic Smurf Village
{20 30} Doctor  Galaxy                 {32 51} Strahd  Descent to Hell
{ 5 15} Vougon  Gnome Village          {10 15} Merc    Troll Den
{ 5 10} Alfa    Graveyard              { 5 20} Hatchet Valley of the Elves
{ 5 20} Alfa    Holy Grove             { 5 30} Tyrst   Wyvern's Tower

<<186>>
```

</details>

### Step 283: `Pilgrim: areas all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
No argument is used with this command.

<<186>>
```

</details>

### Step 284: `Pilgrim: socials`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (43 lines).

<details><summary>output</summary>

```text
gack        kiss        bounce      smile       dance       cackle
laugh       giggle      shake       puke        growl       scream
comfort     sigh        sulk        hug         snuggle     cuddle
nuzzle      cry         poke        accuse      grin        bow
applaud     blush       burp        chuckle     clap        cough
curtsey     fart        flip        fondle      frown       gasp
glare       groan       grope       hiccup      lick        love
moan        nibble      pout        ruffle      shiver      shrug
sing        slap        smirk       snap        sneeze      snicker
sniff       snore       squeeze     stare       strut       thank
twiddle     wave        whistle     wiggle      wink        yawn
snowball    french      comb        massage     tickle      pat
curse       pray        beg         cringe      daydream    fume
grovel      hop         nudge       ponder      punch       snarl
spank       hand        yodel       faint       pinch       stroke
apologize   caress      stagger     snort       slobber     blink
tease       knee        flirt       tip         lust        flutter
bark        howl        babble      ramble      hush        threaten
roll        swoon       bird        eyebrow     serenade    grimace
boggle      beckon      wonder      worry       drool       nod
purr        point       rub         bleed       highfive    propose
peer        worship     bearhug     innocent    collapse    stretch
spam        boast       squirm      moo         moon        goose
wince       type        brb         mutter      rofl        sob
pant        whine       flex        embrace     duck        bonk
squeal      tackle      spit        life        mosh        flinch
air         tweak       peck        explode     raspberry   flash
strip       undress     tongue      view        grumble     cheer
plead       charge      criticize   run         judge       insane
cover       flare       head        pie         cower       noogie
yeehaw      pissed      passout     adjust      scratch     meditate
bkiss       beer        bcatch      claw        rose        laces
tag         tank        starve      aargh       homework    puff
yae         lightbulb   voodoo      ogg         confused    beam
bite        discodance  scuff       whap        lag         chortle
zerbert     twitch      leer        polite      mischievous accept
anticipate  shudder     powertrip   mull        wait        bat
sage        contemplate agree       toast       conspire    support
pound       wrist       romeo       camel       whip        cramp
make        sweep       buff        liver       wrestle     tie
tight       fatality    yowl        silly

<<186>>
```

</details>

### Step 285: `Pilgrim: show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Affects will now be shown in score.

<<186>>
```

</details>

### Step 286: `Pilgrim: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Pilgrim the Cut-Throat, level 20, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 186/186 hit, 138/138 mana, 214/214 movement.
You have 15 practices and 8 training sessions.
You are carrying 4/71 items with weight 13/180 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
You have scored 20000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Hitroll: 1  Damroll: 0.
Alignment: 0.  You are neutral.
You are not affected by any spells.

<<186>>
```

</details>

### Step 287: `Pilgrim: show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Affects will no longer be shown in score.

<<186>>
```

</details>

### Step 288: `Pilgrim: brief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Short descriptions activated.

<<186>>
```

</details>

### Step 289: `Pilgrim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Pilgrim is lying here.
Quester is here.
Rival is here.
Harnessimp is here.

<<186>>
```

</details>

### Step 290: `Pilgrim: brief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Full descriptions activated.

<<186>>
```

</details>

### Step 291: `Pilgrim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Pilgrim is lying here.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 292: `Pilgrim: info`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
weather
Creation points: 40

<<186>>
```

</details>

### Step 293: `Pilgrim: info all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (11 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          cleric basics
thief basics         warrior basics       mage default
cleric default       thief default        warrior default
weaponsmaster        attack               beguiling
benedictions         combat               creation
curative             detection            draconian
enchantment          enhancement          harmful
healing              illusion             maladictions
protective           transportation       weather

<<186>>
```

</details>

### Step 294: `Pilgrim: info weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
call lightning       control weather      faerie fire
faerie fog           lightning bolt

<<186>>
```

</details>

### Step 295: `Pilgrim: info frobnicate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
No group of that name exist.
Type 'groups all' or 'info all' for a full listing.

<<186>>
```

</details>

### Step 296: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<26>>
```

</details>

### Step 297: `Harnessimp: load obj 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<26>>
```

</details>

### Step 298: `Harnessimp: load obj 3022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<26>>
```

</details>

### Step 299: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 300: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<26>>
```

</details>

### Step 301: `Harnessimp: give cap Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilgrim.

<<26>>
```

</details>

### Step 302: `Harnessimp: give small Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small sword to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small sword.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to Pilgrim.

<<26>>
```

</details>

### Step 303: `Harnessimp: give long Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a long sword to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a long sword.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a long sword to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a long sword to Pilgrim.

<<26>>
```

</details>

### Step 304: `Harnessimp: give bread Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<26>>
```

</details>

### Step 305: `Harnessimp: give bread Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Pilgrim.

<<26>>
```

</details>

### Step 306: `Pilgrim: read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Pilgrim is lying here.
Quester the Master Knight is here.
Rival the Cardinal of the Heavens is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 307: `Pilgrim: read cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
A leather cap is lying on the ground.

<<186>>
```

</details>

### Step 308: `Pilgrim: read frobnicate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<186>>
```

</details>

### Step 309: `Pilgrim: compare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Compare what to what?

<<186>>
```

</details>

### Step 310: `Pilgrim: compare frobnicate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<186>>
```

</details>

### Step 311: `Pilgrim: compare cap frobnicate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<186>>
```

</details>

### Step 312: `Pilgrim: compare cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't wearing anything comparable.

<<186>>
```

</details>

### Step 313: `Pilgrim: compare long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
A long sword looks better than a sub issue sword.

<<186>>
```

</details>

### Step 314: `Pilgrim: compare small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
A small sword looks worse than a sub issue sword.

<<186>>
```

</details>

### Step 315: `Pilgrim: compare long small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
A long sword looks better than a small sword.

<<186>>
```

</details>

### Step 316: `Pilgrim: compare small long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
A small sword looks worse than a long sword.

<<186>>
```

</details>

### Step 317: `Pilgrim: compare small small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You compare a small sword to itself.  It looks about the same.

<<186>>
```

</details>

### Step 318: `Pilgrim: compare cap long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't compare a leather cap and a long sword.

<<186>>
```

</details>

### Step 319: `Pilgrim: compare cap vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<186>>
```

</details>

### Step 320: `Pilgrim: compare bread 2.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't compare a bread and a bread.

<<186>>
```

</details>

### Step 321: `Pilgrim: wear cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim wears a leather cap on his head.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You wear a leather cap on your head.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim wears a leather cap on his head.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim wears a leather cap on his head.

<<26>>
```

</details>

### Step 322: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<26>>
```

</details>

### Step 323: `Harnessimp: give cap Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilgrim.

<<26>>
```

</details>

### Step 324: `Pilgrim: compare cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
A leather cap and a leather cap look about the same.

<<186>>
```

</details>

### Step 325: `Pilgrim: drop cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a leather cap.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather cap.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a leather cap.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a leather cap.

<<26>>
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

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<26>>
```

</details>

### Step 327: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<26>>
```

</details>

### Step 328: `Harnessimp: set obj cap v0 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 329: `Harnessimp: give cap Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Pilgrim.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilgrim.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Pilgrim.

<<26>>
```

</details>

### Step 330: `Pilgrim: compare cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
A leather cap looks better than a leather cap.

<<186>>
```

</details>

### Step 331: `Pilgrim: remove cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a leather cap.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a leather cap.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a leather cap.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim stops using a leather cap.

<<26>>
```

</details>

### Step 332: `Pilgrim: drop all.cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a leather cap.
Pilgrim drops a leather cap.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a leather cap.
You drop a leather cap.

<<186>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a leather cap.
Pilgrim drops a leather cap.

<<247>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a leather cap.
Pilgrim drops a leather cap.

<<26>>
```

</details>

### Step 333: `Pilgrim: drop all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a bread.
Pilgrim drops a bread.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a bread.
You drop a bread.

<<186>>
```

</details>

#### Rival

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a bread.
Pilgrim drops a bread.

<<247>>
```

</details>

#### Quester

Same on both (5 lines).

<details><summary>output</summary>

```text

Pilgrim drops a bread.
Pilgrim drops a bread.

<<26>>
```

</details>

### Step 334: `Pilgrim: drop long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a long sword.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a long sword.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a long sword.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a long sword.

<<26>>
```

</details>

### Step 335: `Pilgrim: drop small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a small sword.

<<20>>
```

</details>

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small sword.

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a small sword.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Pilgrim drops a small sword.

<<26>>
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

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<26>>
```

</details>

### Step 337: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 269, port 269.
RNG trace: 269 draws in 232 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 338: `Harnessimp: rngseed 312010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 339: `Pilgrim: heal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<186>>
```

</details>

### Step 340: `Harnessimp: load mob 3012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the healer!

<<186>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the healer!

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the healer!

<<26>>
```

</details>

### Step 341: `Harnessimp: set char Pilgrim gold 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 342: `Harnessimp: set char Pilgrim silver 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 343: `Harnessimp: set char Pilgrim hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 344: `Pilgrim: heal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (14 lines).

<details><summary>output</summary>

```text
The healer says 'I offer the following spells:'
  light: cure light wounds      10 gold
  serious: cure serious wounds  15 gold
  critic: cure critical wounds  25 gold
  heal: healing spell	      50 gold
  blind: cure blindness         20 gold
  disease: cure disease         15 gold
  poison:  cure poison	      25 gold
  uncurse: remove curse	      50 gold
  refresh: restore movement      5 gold
  mana:  restore mana	      10 gold
 Type heal <type> to be healed.

<<191>>
```

</details>

### Step 345: `Pilgrim: heal frobnicate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The healer says 'Type 'heal' for a list of spells.'

<<191>>
```

</details>

### Step 346: `Pilgrim: heal light`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
The healer says 'You do not have enough gold for my services.'

<<191>>
```

</details>

### Step 347: `Harnessimp: set char Pilgrim gold 200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 348: `Pilgrim: heal light`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The healer utters the words 'judicandus dies'.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
The healer utters the words 'judicandus dies'.
You feel better!

<<205>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus dies'.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus dies'.

<<32>>
```

</details>

### Step 349: `Pilgrim: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<205>>
```

</details>

### Step 350: `Pilgrim: heal mana`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'energizer'.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
The healer utters the words 'energizer'.
A warm glow passes through you.

<<205>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'energizer'.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'energizer'.

<<32>>
```

</details>

### Step 351: `Pilgrim: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<205>>
```

</details>

### Step 352: `Pilgrim: heal refresh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'candusima'.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text
The healer utters the words 'candusima'.
You feel fully refreshed!

<<205>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'candusima'.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'candusima'.

<<32>>
```

</details>

### Step 353: `Pilgrim: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Pilgrim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<205>>
```

</details>

### Step 354: `Harnessimp: purge healer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the healer.

<<205>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the healer.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the healer.

<<32>>
```

</details>

### Step 355: `Harnessimp: stat char Pilgrim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pilgrim
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 205/1000  Mana: 138/138  Move: 214/214  Practices: 15
Lv: 20  Class: thief  Align: 0  Gold: 175  Silver: 0  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 4  Carry weight: 20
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

### Step 356: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 337, port 337.
RNG trace: 430 draws in 368 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 357: `Harnessimp: rngseed 312011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 358: `Pilgrim: count`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
There are 4 characters on, the most so far today.

<<205>>
```

</details>

### Step 359: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly vanish into thin air.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<205>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<32>>
```

</details>

### Step 360: `Pilgrim: count`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
There are 3 characters on, the most on today was 4.

<<205>>
```

</details>

### Step 361: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly fade back into existence.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<205>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<247>>
```

</details>

#### Quester

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<32>>
```

</details>

### Step 362: `Quester: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Quester has left the game.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Quester has left the game.

<<205>>
```

</details>

#### Rival

Same on both (4 lines).

<details><summary>output</summary>

```text

Quester has left the game.

<<247>>
```

</details>

#### Quester

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 363: `Pilgrim: count`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
There are 3 characters on, the most on today was 4.

<<205>>
```

</details>

### Step 364: `Harnessimp: rngstat`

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

### Step 365: `Harnessimp: rngseed 312012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 312012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 366: `Pilgrim: bug The beggar in Limbo never begs.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Bug logged.

<<205>>
```

</details>

### Step 367: `Pilgrim: typo Teh beggar.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Typo logged.

<<205>>
```

</details>

### Step 368: `Pilgrim: bug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Bug logged.

<<205>>
```

</details>

### Step 369: `Pilgrim: typo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pilgrim

Same on both (3 lines).

<details><summary>output</summary>

```text
Typo logged.

<<205>>
```

</details>

### Step 370: `Harnessimp: transfer Rival 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Rival disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Rival disappears in a mushroom cloud.

<<205>>
```

</details>

#### Rival

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Void
  You are floating in nothing.

<<247>>
```

</details>

### Step 371: `Rival: bug A second line, from The Void.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
Bug logged.

<<247>>
```

</details>

### Step 372: `Rival: typo A second typo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Rival

Same on both (3 lines).

<details><summary>output</summary>

```text
Typo logged.

<<247>>
```

</details>

### Step 373: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<205>>
```

</details>

### Step 374: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 375: `Harnessimp: set char beggar level 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 376: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 377: `Harnessimp: switch beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 378: `Harnessimp: nosummon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You are now immune to summoning.

<<30000>>
```

</details>

### Step 379: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 380: `Harnessimp: stat mob beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30000/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: prompt combine
Offense: dodge kick_dirt trip assist_vnum
Immune: summon
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beggar
Long  description: A beggar is here, asking for a few coins.

<<20>>
```

</details>

### Step 381: `Harnessimp: switch beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30000>>
```

</details>

### Step 382: `Harnessimp: nosummon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You are no longer immune to summon.

<<30000>>
```

</details>

### Step 383: `Harnessimp: noloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 384: `Harnessimp: gain list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 385: `Harnessimp: outfit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Find it yourself!

<<30000>>
```

</details>

### Step 386: `Harnessimp: info`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30000>>
```

</details>

### Step 387: `Harnessimp: bug A bug from a mob.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Bug logged.

<<30000>>
```

</details>

### Step 388: `Harnessimp: typo A typo from a mob.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typo logged.

<<30000>>
```

</details>

### Step 389: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 390: `Harnessimp: stat mob beggar`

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
Lv: 5  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: prompt combine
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

### Step 391: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pilgrim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<205>>
```

</details>

### Step 392: `files: bugs.txt (port bug.txt) typos.txt (port typo.txt)`

Passes: stock 0, port 0 (ran 0).

#### bugs.txt (port bug.txt)

Same on both (3 lines).

<details><summary>output</summary>

```text
[    2] Pilgrim: The beggar in Limbo never begs.
[    1] Rival: A second line, from The Void.

```

</details>

#### typos.txt (port typo.txt)

Same on both (3 lines).

<details><summary>output</summary>

```text
[    2] Pilgrim: Teh beggar.
[    1] Rival: A second typo.

```

</details>

### Step 393: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 195, port 195.
RNG trace: 195 draws in 165 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 394: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 367 draws in 327 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
