# Differential run: `imm_world`

| | |
|---|---|
| Scenario | `imm_world` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3d1cb7f |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 5 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12, 14, 100 |
| Steps | 327, 465 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1800 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Lowgod | 13 / 13 |  | telnet |
| 9 | Lowgod: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Viewer | 13 / 13 |  | telnet |
| 11 | Viewer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Nearby | 13 / 13 |  | telnet |
| 13 | Nearby: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | login Farer | 13 / 13 |  | telnet |
| 15 | Farer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Nearby: north | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Nearby: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 18 | Farer: down | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Farer: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 20 | Harnessimp: advance lowgod 58 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 295 / 295 | same |
| 23 | Harnessimp: rngseed 1801 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: load | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: load bogus 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: load mob | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: load mob abc | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: load mob 99999 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: load char 3703 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: load obj | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: load obj abc | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: load obj 99999 | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: load obj 3032 abc | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: load obj 3032 61 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: load obj 3032 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: load obj 3041 10 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: load obj 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Lowgod: load obj 3041 59 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: put potion bag | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: memory | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 45 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 46 | Harnessimp: rngseed 1802 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: clone | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: clone obj nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: clone mob nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: clone nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: clone obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: clone bag | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: clone object pit | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: clone mob viewer | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: clone character monster | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: load obj 3706 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: give helmet wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: force wimpy wear helmet | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: clone wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: look wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: look 2.wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: look in 2.bag | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: owhere potion | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: owhere bag | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: mwhere monster | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: load obj 3022 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: set obj long level 30 | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: put long bag | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: put small bag | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: drop bag | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: load obj 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: drop scimitar | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: load mob 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: trust lowgod 55 | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Lowgod: clone obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Lowgod: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Lowgod: look in 2.bag | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Lowgod: clone obj scimitar | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Lowgod: clone mob acolyte | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Lowgod: clone mob wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Lowgod: look wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: trust lowgod 0 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 300 / 300 | same |
| 90 | Harnessimp: rngseed 1803 | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: purge nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: purge harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: purge 2.monster | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Lowgod: purge harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: purge nearby | 1 (prompt) / 1 (prompt) |  | same |
| 99 | step 2 | 2 / 2 |  | same |
| 100 | login Nearby | 13 / 13 |  | telnet |
| 101 | Nearby: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Nearby: look | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: memory | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 104 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 433 / 433 | same |
| 105 | Harnessimp: rngseed 1804 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: set | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: set bogus | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: set char | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: set char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: set char viewer str | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: set char nosuchone str 18 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: set char viewer str 2 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: set char viewer str 30 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: set char viewer str 17 | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: set char viewer int 30 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: set char viewer int 16 | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: set char viewer wis 30 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: set char viewer wis 15 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: set char viewer dex 2 | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: set char viewer dex 16 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: set char viewer con 30 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: set char viewer con 17 | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: set char viewer sex 3 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: set char viewer sex 2 | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: set char viewer class bogus | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: set char viewer class mage | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: set char viewer level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: set char viewer gold 123 | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: set char viewer silver 45 | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: set char viewer hp -11 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: set char viewer hp 500 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: set char viewer mana 30001 | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: set char viewer mana 400 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: set char viewer move 300 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: set char viewer practice 251 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: set char viewer practice 12 | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: set char viewer train 51 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: set char viewer train 7 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: set char viewer align 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: set char viewer align -350 | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: set char viewer thirst 101 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: set char viewer thirst 20 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: set char viewer drunk 5 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: set char viewer full 30 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: set char viewer hunger -2 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: set char viewer hunger 40 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: set char viewer race bogus | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: set char viewer race dragon | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: set char viewer race elf | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: set char viewer group 3 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: set char viewer bogusfield 3 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: set mob monster class mage | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: set mob monster level 61 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: set mob monster level 12 | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: set mob monster thirst 10 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: set mob monster group 7 | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: set mob monster race dragon | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: set mob monster sex 1 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: set mob monster hp 250 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: stat char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: stat mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Viewer: score | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 615 / 615 | same |
| 165 | Harnessimp: rngseed 1805 | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: set obj | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: set obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: set obj nosuchthing v0 1 | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: set obj bag v0 100 | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: set obj bag value1 7 | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: set obj bag v2 3 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: set obj bag value3 4 | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: set obj bag v4 5 | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: set obj bag extra 64 | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: set obj bag wear 16385 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: set obj bag level 9 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: set obj bag weight 12 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: set obj bag cost 77 | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: set obj bag timer 30 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: set obj bag bogusfield 1 | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: stat obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: set room | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: set room 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: set room 99999 flags 0 | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: set room 3700 flags abc | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: set room 3700 sector 3 | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: set room 3700 flags 8 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: set room 3700 bogusfield 1 | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: set skill | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: set skill viewer | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: set skill viewer dagger | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: set skill nosuchone dagger 50 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: set skill monster dagger 50 | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: set skill viewer nosuchskill 50 | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: set skill viewer dagger abc | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: set skill viewer dagger 101 | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: set skill viewer dagger 75 | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Viewer: practice | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: set spell viewer all 40 | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Viewer: skills | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Viewer: spells | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: set room 3700 flags 12 | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: set room 3700 sector 0 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 422 / 422 | same |
| 207 | Harnessimp: rngseed 1806 | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: string | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: string char | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: string char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: string char viewer title | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: string char nosuchone short A nobody | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: string char viewer name Newname | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: string char viewer title the Renamed | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: string char viewer short a strung viewer | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: string char viewer long A strung viewer stands here. | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: string char viewer description A viewer, strung by an imp. | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: string char viewer spec spec_fido | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: string mob monster name monster strung | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: string mob monster short the strung monster | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: string mob monster long The strung monster is here. | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: string mob monster desc A strung monster. | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: string mob monster title the Monster | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: string mob monster spec spec_nothing | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: string mob monster spec spec_fido | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: string mob monster bogusfield x | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: string obj nosuchthing short x | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: string obj bag name bag strung | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: string obj bag short a strung bag | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: string obj bag long A strung bag lies here. | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: string obj bag ed | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: string obj bag extended strung A strung extra description. | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: string obj bag bogusfield x | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: string bogus viewer name x | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: look strung | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: stat mob strung | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: stat obj strung | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Viewer: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 526 / 526 | same |
| 243 | Harnessimp: rngseed 1807 | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: flag | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: flag mob | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: flag mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: flag mob monster act | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: flag obj bag extra glow | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: flag mob nosuchone act sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: flag mob monster bogus sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: flag mob monster act +aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: flag mob monster act + aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: flag mob monster act - aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: flag mob monster act = sentinel scavenger | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: flag mob monster act nosuchflag | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: flag mob monster act scavenger | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: flag mob monster aff + sanctuary | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: flag mob monster imm + fire | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: flag mob monster res + cold | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: flag mob monster vuln + light | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: flag mob monster form - edible | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: flag mob monster parts + wings | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: flag mob monster comm + quiet | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: flag mob monster plr + killer | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: flag char viewer act + sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: flag char viewer form + edible | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: flag char viewer parts + wings | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: flag char viewer comm + quiet | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: flag char viewer comm - quiet | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: flag char viewer plr holylight | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: flag char viewer aff + flying | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: stat mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: stat char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: flag char viewer aff + invisible | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: flag char viewer aff - invisible | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: flag char viewer aff - flying | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: flag char viewer plr holylight | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: stat char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 458 / 458 | same |
| 287 | Harnessimp: rngseed 1808 | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: echo | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: echo A local echo. | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: gecho | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: gecho A global echo. | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: zecho | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: zecho A zone echo. | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: pecho | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: pecho viewer | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: pecho nosuchone Hello. | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: pecho viewer A personal echo. | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: pecho lowgod A personal echo to a god. | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: pecho monster An echo to a mob. | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Lowgod: echo A lower local echo. | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Lowgod: gecho A lower global echo. | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Lowgod: zecho A lower zone echo. | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Lowgod: pecho harnessimp A lower personal echo. | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Lowgod: pecho viewer A lower echo to a mortal. | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 334 / 334 | same |
| 306 | Harnessimp: rngseed 1809 | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: dump | 1 (prompt) / 1 (prompt) |  | same |
| 308 | files: mem.dmp mob.dmp obj.dmp | 0 / 0 |  | 1 allowed |
| 309 | Harnessimp: guild | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: guild viewer | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: guild nosuchone rom | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: guild viewer bogusclan | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: whois viewer | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: guild viewer loner | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: whois viewer | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: guild viewer none | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: whois viewer | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: guild monster loner | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: guild viewer loner | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: guild viewer n | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: whois viewer | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: penalty | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Lowgod: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 339 / 339 | same |
| 327 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 1800`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1800.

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

### Step 8: `login Lowgod`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Lowgod: stock WILL ECHO after 'Give me a password for Lowgod: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Lowgod: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Lowgod (Y/N)? New character.
Give me a password for Lowgod:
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

### Step 9: `Lowgod: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Viewer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Viewer: stock WILL ECHO after 'Give me a password for Viewer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Viewer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer has entered the game.

<<20>>
```

</details>

#### Viewer

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Viewer (Y/N)? New character.
Give me a password for Viewer:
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
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Viewer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Nearby`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Nearby: stock WILL ECHO after 'Give me a password for Nearby: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Nearby: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby has entered the game.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby has entered the game.

<<20>>
```

</details>

#### Nearby

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Nearby (Y/N)? New character.
Give me a password for Nearby:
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
Viewer the Swordpupil is here.
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Nearby: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `login Farer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Farer: stock WILL ECHO after 'Give me a password for Farer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Farer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Farer

Same on both (48 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Farer (Y/N)? New character.
Give me a password for Farer:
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
Nearby the Swordpupil is here.
Viewer the Swordpupil is here.
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 15: `Farer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 16: `Nearby: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby leaves north.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby leaves north.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby leaves north.

<<20>>
```

</details>

#### Nearby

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

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby leaves north.

<<20>>
```

</details>

### Step 17: `Nearby: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Nearby

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 18: `Farer: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Farer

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

### Step 19: `Farer: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Farer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: advance lowgod 58`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 58.

<<20>>
```

</details>

### Step 21: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 22: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 295, port 295.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 23: `Harnessimp: rngseed 1801`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1801.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 24: `Harnessimp: load`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Syntax:
  load mob <vnum>
  load obj <vnum> <level>

<<20>>
```

</details>

### Step 25: `Harnessimp: load bogus 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Syntax:
  load mob <vnum>
  load obj <vnum> <level>

<<20>>
```

</details>

### Step 26: `Harnessimp: load mob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: load mob <vnum>.

<<20>>
```

</details>

### Step 27: `Harnessimp: load mob abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: load mob <vnum>.

<<20>>
```

</details>

### Step 28: `Harnessimp: load mob 99999`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No mob has that vnum.

<<20>>
```

</details>

### Step 29: `Harnessimp: load mob 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 30: `Harnessimp: load char 3703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<20>>
```

</details>

### Step 31: `Harnessimp: load obj`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: load obj <vnum> <level>.

<<20>>
```

</details>

### Step 32: `Harnessimp: load obj abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: load obj <vnum> <level>.

<<20>>
```

</details>

### Step 33: `Harnessimp: load obj 99999`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No object has that vnum.

<<20>>
```

</details>

### Step 34: `Harnessimp: load obj 3032 abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: oload <vnum> <level>.

<<20>>
```

</details>

### Step 35: `Harnessimp: load obj 3032 61`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level must be be between 0 and your level.

<<20>>
```

</details>

### Step 36: `Harnessimp: load obj 3032 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level must be be between 0 and your level.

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

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 38: `Harnessimp: load obj 3041 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a yellow potion of see invisible!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a yellow potion of see invisible!

<<20>>
```

</details>

### Step 39: `Harnessimp: load obj 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the donation pit!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the donation pit!

<<20>>
```

</details>

### Step 40: `Lowgod: load obj 3041 59`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Level must be be between 0 and your level.

<<20>>
```

</details>

### Step 41: `Harnessimp: put potion bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a yellow potion of see invisible in a bag.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a yellow potion of see invisible in a bag.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a yellow potion of see invisible in a bag.

<<20>>
```

</details>

### Step 42: `Harnessimp: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bag
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 43: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     A pit for sacrifices is in front of the altar.
There is a wimpy monster leashed here.
There is a monster leashed here.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 44: `Harnessimp: memory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Affects   743
Areas      48
ExDes    1115
Exits    7320
Helps     248
Socials   244
Mobs      986(986 new format)
(in use) 2177
Objs     1265(1265 new format)
Resets   5096
Rooms    3126
Shops      62
Strings 17058 strings of 1382899 bytes (max 1413120).
Perms   28660 blocks  of 2928096 bytes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>Affects   743
Areas      48
ExDes    1115
Exits    7320
Helps     251
Socials   244
Mobs      986(986 new format)
(in use) 2177
Objs     1265(1265 new format)
Resets   5096
Rooms    3126
Shops      62

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 44.1 (changed) allowed: PORT-DESIGN. The "Port-only helps" ruling: "help entries the port adds for its own or stock immortal commands (for example DEBUG, SSET, OWHERE) are kept as port design". Stock has no such help. @@
-Helps     248
+Helps     251
@@ hunk 44.2 (stock only) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. @@
-Strings 17058 strings of 1382899 bytes (max 1413120).
-Perms   28660 blocks  of 2928096 bytes.
```

### Step 45: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 46: `Harnessimp: rngseed 1802`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1802.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 47: `Harnessimp: clone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Clone what?

<<20>>
```

</details>

### Step 48: `Harnessimp: clone obj nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't see that here.

<<20>>
```

</details>

### Step 49: `Harnessimp: clone mob nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't see that here.

<<20>>
```

</details>

### Step 50: `Harnessimp: clone nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't see that here.

<<20>>
```

</details>

### Step 51: `Harnessimp: clone obj bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bag.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag.

<<20>>
```

</details>

### Step 52: `Harnessimp: clone bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bag.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag.

<<20>>
```

</details>

### Step 53: `Harnessimp: clone object pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone the donation pit.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the donation pit.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the donation pit.

<<20>>
```

</details>

### Step 54: `Harnessimp: clone mob viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can only clone mobiles.

<<20>>
```

</details>

### Step 55: `Harnessimp: clone character monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone the wimpy monster.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster.

<<20>>
```

</details>

### Step 56: `Harnessimp: load obj 3706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a sub issue helmet!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a sub issue helmet!

<<20>>
```

</details>

### Step 57: `Harnessimp: give helmet wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a sub issue helmet to the wimpy monster.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a sub issue helmet to the wimpy monster.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a sub issue helmet to the wimpy monster.

<<20>>
```

</details>

### Step 58: `Harnessimp: force wimpy wear helmet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The wimpy monster wears a sub issue helmet on its head.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The wimpy monster wears a sub issue helmet on its head.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

The wimpy monster wears a sub issue helmet on its head.

<<20>>
```

</details>

### Step 59: `Harnessimp: clone wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone the wimpy monster.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster.

<<20>>
```

</details>

### Step 60: `Harnessimp: look wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He looks wimpy.  You feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
The wimpy monster is in excellent condition.

The wimpy monster is using:
<worn on head>      a sub issue helmet

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at the wimpy monster.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at the wimpy monster.

<<20>>
```

</details>

### Step 61: `Harnessimp: look 2.wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He looks wimpy.  You feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
The wimpy monster is in excellent condition.

The wimpy monster is using:
<worn on head>      a sub issue helmet

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at the wimpy monster.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at the wimpy monster.

<<20>>
```

</details>

### Step 62: `Harnessimp: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
( 3) a bag
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 63: `Harnessimp: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a yellow potion of see invisible

<<20>>
```

</details>

### Step 64: `Harnessimp: look in 2.bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a yellow potion of see invisible

<<20>>
```

</details>

### Step 65: `Harnessimp: owhere potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (77 lines).

<details><summary>output</summary>

```text
  1) a yellow potion of see invisible is carried by Harnessimp [Room 3700]
  2) a yellow potion of see invisible is carried by Harnessimp [Room 3700]
  3) a yellow potion of see invisible is carried by Harnessimp [Room 3700]
  4) a dark red potion is carried by a ranger [Room 1703]
  5) a dark red potion is carried by the ancient wyvern [Room 1648]
  6) a dark red potion is carried by the gargoyle shaman [Room 1638]
  7) a potion is in The Storage Room [Room 7882]
  8) a potion is in The Storage Room [Room 7882]
  9) a potion is in The Storage Room [Room 7882]
 10) a potion is in The Storage Room [Room 7882]
 11) a potion is in The Storage Room [Room 7882]
 12) a potion is in The Storage Room [Room 7882]
 13) a potion is in The Storage Room [Room 7882]
 14) a potion is in The Storage Room [Room 7846]
 15) a potion is in The Storage Room [Room 7846]
 16) a potion is in The Storage Room [Room 7846]
 17) a pink potion is carried by Papa Smurf [Room 125]
 18) an neon blue potion is in The Treasury [Room 7200]
 19) a deep-green potion is carried by Elvira [Room 9623]
 20) a crystal clear potion is carried by Elvira [Room 9623]
 21) an off white potion is carried by Elvira [Room 9623]
 22) a dark blue potion is carried by Elvira [Room 9623]
 23) a black potion is carried by the orc [Room 4160]
 24) a purple potion is carried by the large hobgoblin [Room 4071]
 25) a purple potion is carried by the large hobgoblin [Room 4064]
 26) a murky green potion is carried by a marsh giant [Room 8313]
 27) a murky green potion is somewhere
 28) a murky green potion is somewhere
 29) a murky green potion is carried by a green troll [Room 8304]
 30) a murky green potion is carried by a green troll [Room 8303]
 31) a misty potion is carried by the Swamp Wraith [Room 2336]
 32) a milky white potion is carried by the Mad Alchemist [Room 1388]
 33) an effervescent potion is carried by the Mad Alchemist [Room 1388]
 34) a green potion is carried by the Mad Alchemist [Room 1388]
 35) a bright red potion is carried by the Mad Alchemist [Room 1388]
 36) a bloody potion is carried by a gnome guard [Room 1519]
 37) a pink potion is carried by The giant, purple sand worm [Room 5028]
 38) magenta potion is carried by the screaming harpy leader [Room 9123]
 39) a magenta potion is carried by the holy Draconian [Room 2214]
 40) a cyan potion is somewhere
 41) an amber potion is carried by the nanny [Room 6604]
 42) an amber potion is carried by the nanny [Room 6602]
 43) a misty potion is carried by some mist [Room 2043]
 44) a misty potion is carried by some mist [Room 2043]
 45) a misty potion is carried by some mist [Room 2043]
 46) a misty potion is carried by some mist [Room 2042]
 47) a misty potion is carried by some mist [Room 2041]
 48) a misty potion is carried by some mist [Room 2041]
 49) a misty potion is carried by some mist [Room 2040]
 50) a misty potion is carried by some mist [Room 2040]
 51) a misty potion is carried by some mist [Room 2033]
 52) a silvery-colored potion is carried by An evil gish [Room 7763]
 53) a silvery-colored potion is carried by An evil gish [Room 7762]
 54) a vial of murky fluid is carried by An insubstantial ghost [Room 7749]
 55) a vial of murky fluid is carried by An insubstantial ghost [Room 7747]
 56) a vial of murky fluid is carried by An insubstantial ghost [Room 7745]
 57) a blue potion is carried by the Donjonkeeper [Room 6370]
 58) a blue potion is carried by the Ki-Rin [Room 6350]
 59) a blue potion is carried by the Ki-Rin [Room 6350]
 60) a blue potion is carried by the Queen Spider [Room 6134]
 61) a yellow potion is carried by the huge, green dragon [Room 6143]
 62) a clear potion is carried by Shudde-M'ell [Room 344]
 63) a potion of true sight is carried by the ancient potion-brewer [Room 3056]
 64) a potion of flying is carried by the ancient potion-brewer [Room 3056]
 65) a potion of negation is carried by the ancient potion-brewer [Room 3056]
 66) a potion of armor is carried by the ancient potion-brewer [Room 3056]
 67) a potion of cure blindness is carried by the ancient potion-brewer [Room 3056]
 68) a bottle of antidote is carried by the ancient potion-brewer [Room 3056]
 69) a potion of cure critical wounds is carried by the ancient potion-brewer [Room 3056]
 70) a potion of cure serious wounds is carried by the ancient potion-brewer [Room 3056]
 71) a potion of cure light wounds is carried by the ancient potion-brewer [Room 3056]
 72) a potion of divine protection is carried by the ancient potion-brewer [Room 3056]
 73) a potion of sanctuary is carried by the ancient potion-brewer [Room 3056]
 74) a potion of healing is carried by the ancient potion-brewer [Room 3056]
 75) a yellow potion of see invisible is carried by the wizard [Room 3033]

<<20>>
```

</details>

### Step 66: `Harnessimp: owhere bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
  1) a bag is carried by Harnessimp [Room 3700]
  2) a bag is carried by Harnessimp [Room 3700]
  3) a bag is carried by Harnessimp [Room 3700]
  4) a bag is carried by the grocer [Room 3010]
  5) a bag is carried by the shopkeeper [Room 1105]

<<20>>
```

</details>

### Step 67: `Harnessimp: mwhere monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
  1) [ 3703] the wimpy monster            [ 3700] Entrance to Mud School
  2) [ 3703] the wimpy monster            [ 3700] Entrance to Mud School
  3) [ 3703] the wimpy monster            [ 3700] Entrance to Mud School
  4) [ 3702] the monster                  [ 3700] Entrance to Mud School
  5) [ 3705] the wimpy aggressive monster [ 3714] A Cage
  6) [ 3704] the aggressive monster       [ 3713] A Cage
  7) [ 3703] the wimpy monster            [ 3715] A Cage
  8) [ 3702] the monster                  [ 3716] A Cage
  9) [ 7013] the horrifying mudmonster    [ 7412] The stalagmite tunnel
 10) [ 7013] the horrifying mudmonster    [ 7403] Cave T-cross
 11) [ 7000] the horrifying mudmonster    [ 7280] The entrance.
 12) [ 7000] the horrifying mudmonster    [ 7281] The corridor.
 13) [ 7000] the horrifying mudmonster    [ 7281] The corridor.
 14) [ 7013] the horrifying mudmonster    [ 7286] The hells yard
 15) [ 7000] the horrifying mudmonster    [ 7286] The hells yard
 16) [ 7000] the horrifying mudmonster    [ 7103] A muddy bend in the sewer system
 17) [ 7000] the horrifying mudmonster    [ 7103] A muddy bend in the sewer system
 18) [ 9229] the Rock Monster             [ 9242] The Burning Gardens

<<20>>
```

</details>

### Step 68: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (15 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
There is a wimpy monster leashed here.
There is a wimpy monster leashed here.
There is a wimpy monster leashed here.
There is a monster leashed here.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 69: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 70: `Harnessimp: load obj 3022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

### Step 71: `Harnessimp: load obj 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<20>>
```

</details>

### Step 72: `Harnessimp: set obj long level 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 73: `Harnessimp: put long bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a long sword in a bag.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a long sword in a bag.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a long sword in a bag.

<<20>>
```

</details>

### Step 74: `Harnessimp: put small bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a small sword in a bag.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a small sword in a bag.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a small sword in a bag.

<<20>>
```

</details>

### Step 75: `Harnessimp: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A bag holds:
     a small sword
     a long sword

<<20>>
```

</details>

### Step 76: `Harnessimp: drop bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bag.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

### Step 77: `Harnessimp: load obj 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Hassan's scimitar!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Hassan's scimitar!

<<20>>
```

</details>

### Step 78: `Harnessimp: drop scimitar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop Hassan's scimitar.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops Hassan's scimitar.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops Hassan's scimitar.

<<20>>
```

</details>

### Step 79: `Harnessimp: load mob 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the acolyte of Zump!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the acolyte of Zump!

<<20>>
```

</details>

### Step 80: `Harnessimp: trust lowgod 55`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 81: `Lowgod: clone obj bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Lowgod has created a bag.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bag.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod has created a bag.

<<20>>
```

</details>

### Step 82: `Lowgod: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a small sword

<<20>>
```

</details>

### Step 83: `Lowgod: look in 2.bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text
A bag holds:
     a small sword
     a long sword

<<20>>
```

</details>

### Step 84: `Lowgod: clone obj scimitar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Your powers are not great enough for such a task.

<<20>>
```

</details>

### Step 85: `Lowgod: clone mob acolyte`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Your powers are not great enough for such a task.

<<20>>
```

</details>

### Step 86: `Lowgod: clone mob wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod has created the wimpy monster.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone the wimpy monster.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod has created the wimpy monster.

<<20>>
```

</details>

### Step 87: `Lowgod: look wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod looks at the wimpy monster.

<<20>>
```

</details>

#### Lowgod

Same on both (8 lines).

<details><summary>output</summary>

```text
He looks wimpy.  You feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
The wimpy monster is in excellent condition.

The wimpy monster is using:
<worn on head>      a sub issue helmet

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod looks at the wimpy monster.

<<20>>
```

</details>

### Step 88: `Harnessimp: trust lowgod 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 89: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 300, port 300.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 90: `Harnessimp: rngseed 1803`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1803.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 91: `Harnessimp: purge nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 92: `Harnessimp: purge harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ho ho ho.

<<20>>
```

</details>

### Step 93: `Harnessimp: purge 2.monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the wimpy monster.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the wimpy monster.

<<20>>
```

</details>

### Step 94: `Lowgod: purge harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Lowgod tried to purge you!

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Maybe that wasn't a good idea...

<<20>>
```

</details>

### Step 95: `Harnessimp: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You drop a bag.
You drop a bag.
You drop a bag.
You drop a map of the city of Midgaard.

<<20>>
```

</details>

#### Lowgod

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.
Harnessimp drops a bag.
Harnessimp drops a bag.
Harnessimp drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Viewer

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.
Harnessimp drops a bag.
Harnessimp drops a bag.
Harnessimp drops a map of the city of Midgaard.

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

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 97: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (12 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
(White Aura) An acolyte of Zump welcomes you to mud school.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 98: `Harnessimp: purge nearby`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp disintegrates Nearby.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp disintegrates Nearby.

<<20>>
```

</details>

#### Nearby

Same on both (2 lines).

<details><summary>output</summary>

```text
[connection closed]

```

</details>

### Step 99: `step 2`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 100: `login Nearby`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Nearby: stock WILL ECHO after 'Give me a password for Nearby: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Nearby: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby has entered the game.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby has entered the game.

<<20>>
```

</details>

#### Nearby

Same on both (49 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Nearby (Y/N)? New character.
Give me a password for Nearby:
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
( 2) A pit for sacrifices is in front of the altar.
(White Aura) An acolyte of Zump welcomes you to mud school.
Viewer the Swordpupil is here.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 101: `Nearby: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 102: `Nearby: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
(White Aura) An acolyte of Zump welcomes you to mud school.
Viewer the Swordpupil is here.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 103: `Harnessimp: memory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Affects   743
Areas      48
ExDes    1115
Exits    7320
Helps     248
Socials   244
Mobs      986(986 new format)
(in use) 2176
Objs     1265(1265 new format)
Resets   5096
Rooms    3126
Shops      62
Strings 17058 strings of 1382899 bytes (max 1413120).
Perms   28691 blocks  of 2961472 bytes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>Affects   743
Areas      48
ExDes    1115
Exits    7320
Helps     251
Socials   244
Mobs      986(986 new format)
(in use) 2176
Objs     1265(1265 new format)
Resets   5096
Rooms    3126
Shops      62

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 103.1 (changed) allowed: PORT-DESIGN. The "Port-only helps" ruling: "help entries the port adds for its own or stock immortal commands (for example DEBUG, SSET, OWHERE) are kept as port design". Stock has no such help. @@
-Helps     248
+Helps     251
@@ hunk 103.2 (stock only) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. @@
-Strings 17058 strings of 1382899 bytes (max 1413120).
-Perms   28691 blocks  of 2961472 bytes.
```

### Step 104: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 433, port 433.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 105: `Harnessimp: rngseed 1804`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1804.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 106: `Harnessimp: load mob 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 107: `Harnessimp: set`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  set mob   <name> <field> <value>
  set obj   <name> <field> <value>
  set room  <room> <field> <value>
  set skill <name> <spell or skill> <value>

<<20>>
```

</details>

### Step 108: `Harnessimp: set bogus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  set mob   <name> <field> <value>
  set obj   <name> <field> <value>
  set room  <room> <field> <value>
  set skill <name> <spell or skill> <value>

<<20>>
```

</details>

### Step 109: `Harnessimp: set char`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax:
  set char <name> <field> <value>
  Field being one of:
    str int wis dex con sex class level
    race group gold silver hp mana move prac
    align train thirst hunger drunk full

<<20>>
```

</details>

### Step 110: `Harnessimp: set char viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax:
  set char <name> <field> <value>
  Field being one of:
    str int wis dex con sex class level
    race group gold silver hp mana move prac
    align train thirst hunger drunk full

<<20>>
```

</details>

### Step 111: `Harnessimp: set char viewer str`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax:
  set char <name> <field> <value>
  Field being one of:
    str int wis dex con sex class level
    race group gold silver hp mana move prac
    align train thirst hunger drunk full

<<20>>
```

</details>

### Step 112: `Harnessimp: set char nosuchone str 18`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 113: `Harnessimp: set char viewer str 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Strength range is 3 to 21
.
<<20>>
```

</details>

### Step 114: `Harnessimp: set char viewer str 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Strength range is 3 to 21
.
<<20>>
```

</details>

### Step 115: `Harnessimp: set char viewer str 17`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 116: `Harnessimp: set char viewer int 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Intelligence range is 3 to 18.

<<20>>
```

</details>

### Step 117: `Harnessimp: set char viewer int 16`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 118: `Harnessimp: set char viewer wis 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Wisdom range is 3 to 18.

<<20>>
```

</details>

### Step 119: `Harnessimp: set char viewer wis 15`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 120: `Harnessimp: set char viewer dex 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Dexterity range is 3 to 18.

<<20>>
```

</details>

### Step 121: `Harnessimp: set char viewer dex 16`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 122: `Harnessimp: set char viewer con 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Constitution range is 3 to 18.

<<20>>
```

</details>

### Step 123: `Harnessimp: set char viewer con 17`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 124: `Harnessimp: set char viewer sex 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Sex range is 0 to 2.

<<20>>
```

</details>

### Step 125: `Harnessimp: set char viewer sex 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 126: `Harnessimp: set char viewer class bogus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Possible classes are: mage cleric thief warrior.

<<20>>
```

</details>

### Step 127: `Harnessimp: set char viewer class mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 128: `Harnessimp: set char viewer level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on PC's.

<<20>>
```

</details>

### Step 129: `Harnessimp: set char viewer gold 123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 130: `Harnessimp: set char viewer silver 45`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 131: `Harnessimp: set char viewer hp -11`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Hp range is -10 to 30,000 hit points.

<<20>>
```

</details>

### Step 132: `Harnessimp: set char viewer hp 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 133: `Harnessimp: set char viewer mana 30001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Mana range is 0 to 30,000 mana points.

<<20>>
```

</details>

### Step 134: `Harnessimp: set char viewer mana 400`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 135: `Harnessimp: set char viewer move 300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 136: `Harnessimp: set char viewer practice 251`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Practice range is 0 to 250 sessions.

<<20>>
```

</details>

### Step 137: `Harnessimp: set char viewer practice 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 138: `Harnessimp: set char viewer train 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Training session range is 0 to 50 sessions.

<<20>>
```

</details>

### Step 139: `Harnessimp: set char viewer train 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 140: `Harnessimp: set char viewer align 1001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Alignment range is -1000 to 1000.

<<20>>
```

</details>

### Step 141: `Harnessimp: set char viewer align -350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 142: `Harnessimp: set char viewer thirst 101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Thirst range is -1 to 100.

<<20>>
```

</details>

### Step 143: `Harnessimp: set char viewer thirst 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 144: `Harnessimp: set char viewer drunk 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 145: `Harnessimp: set char viewer full 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 146: `Harnessimp: set char viewer hunger -2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Full range is -1 to 100.

<<20>>
```

</details>

### Step 147: `Harnessimp: set char viewer hunger 40`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 148: `Harnessimp: set char viewer race bogus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That is not a valid race.

<<20>>
```

</details>

### Step 149: `Harnessimp: set char viewer race dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That is not a valid player race.

<<20>>
```

</details>

### Step 150: `Harnessimp: set char viewer race elf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 151: `Harnessimp: set char viewer group 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Only on NPCs.

<<20>>
```

</details>

### Step 152: `Harnessimp: set char viewer bogusfield 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax:
  set char <name> <field> <value>
  Field being one of:
    str int wis dex con sex class level
    race group gold silver hp mana move prac
    align train thirst hunger drunk full

<<20>>
```

</details>

### Step 153: `Harnessimp: set mob monster class mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Mobiles have no class.

<<20>>
```

</details>

### Step 154: `Harnessimp: set mob monster level 61`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level range is 0 to 60.

<<20>>
```

</details>

### Step 155: `Harnessimp: set mob monster level 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 156: `Harnessimp: set mob monster thirst 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 157: `Harnessimp: set mob monster group 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 158: `Harnessimp: set mob monster race dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 159: `Harnessimp: set mob monster sex 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 160: `Harnessimp: set mob monster hp 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Harnessimp: stat char viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Viewer
Vnum: 0  Format: pc  Race: elf  Group: 0  Sex: female  Room: 3700
Str: 17(17)  Int: 16(16)  Wis: 15(15)  Dex: 16(16)  Con: 17(17)
Hp: 20/500  Mana: 100/400  Move: 100/300  Practices: 12
Lv: 1  Class: mage  Align: -350  Gold: 123  Silver: 45  Exp: 1000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 3  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 20  Hunger: 40  Full: 30  Drunk: 5
Carry number: 5  Carry weight: 19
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

### Step 162: `Harnessimp: stat mob monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: monster
Vnum: 3702  Format: new  Race: dragon  Group: 7  Sex: male  Room: 3700
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 16/250  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 13  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d3  Message:  claw
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Immune: summon charm
Vulnerable: magic
Form: edible biped mammal
Parts: head arms legs heart brains guts feet ears eyes tail claws
Master: (none)  Leader: (none)  Pet: (none)
Short description: the monster
Long  description: There is a monster leashed here.

<<20>>
```

</details>

### Step 163: `Viewer: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Viewer the Swordpupil, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: mage
You have 23/500 hit, 104/400 mana, 115/300 movement.
You have 12 practices and 7 training sessions.
You are carrying 5/52 items with weight 19/182 pounds.
Str: 17(17)  Int: 16(16)  Wis: 15(15)  Dex: 16(16)  Con: 17(17)
You have scored 1000 exp, and have 123 gold and 45 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are evil.

<<23>>
```

</details>

### Step 164: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 615, port 615.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 165: `Harnessimp: rngseed 1805`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1805.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 166: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<23>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 167: `Harnessimp: set obj`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  set obj <object> <field> <value>
  Field being one of:
    value0 value1 value2 value3 value4 (v1-v4)
    extra wear level weight cost timer

<<20>>
```

</details>

### Step 168: `Harnessimp: set obj bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  set obj <object> <field> <value>
  Field being one of:
    value0 value1 value2 value3 value4 (v1-v4)
    extra wear level weight cost timer

<<20>>
```

</details>

### Step 169: `Harnessimp: set obj nosuchthing v0 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nothing like that in heaven or earth.

<<20>>
```

</details>

### Step 170: `Harnessimp: set obj bag v0 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 171: `Harnessimp: set obj bag value1 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 172: `Harnessimp: set obj bag v2 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 173: `Harnessimp: set obj bag value3 4`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 174: `Harnessimp: set obj bag v4 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 175: `Harnessimp: set obj bag extra 64`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 176: `Harnessimp: set obj bag wear 16385`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 177: `Harnessimp: set obj bag level 9`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 178: `Harnessimp: set obj bag weight 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 179: `Harnessimp: set obj bag cost 77`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 180: `Harnessimp: set obj bag timer 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 181: `Harnessimp: set obj bag bogusfield 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  set obj <object> <field> <value>
  Field being one of:
    value0 value1 value2 value3 value4 (v1-v4)
    extra wear level weight cost timer

<<20>>
```

</details>

### Step 182: `Harnessimp: stat obj bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name(s): bag
Vnum: 3032  Format: new  Type: container  Resets: 1
Short description: a bag
Long description: A small bag.
Wear bits: take hold
Extra bits: magic
Number: 1/0  Weight: 12/12/12 (10th pounds)
Level: 9  Cost: 77  Condition: 0  Timer: 30
In room: 0  In object: (none)  Carried by: Harnessimp  Wear_loc: -1
Values: 50 7 3 4 5
Capacity: 50#  Maximum weight: 4#  flags: closable pickproof closed
Weight multiplier: 5%

<<20>>
```

</details>

### Step 183: `Harnessimp: set room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax:
  set room <location> <field> <value>
  Field being one of:
    flags sector

<<20>>
```

</details>

### Step 184: `Harnessimp: set room 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax:
  set room <location> <field> <value>
  Field being one of:
    flags sector

<<20>>
```

</details>

### Step 185: `Harnessimp: set room 99999 flags 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 186: `Harnessimp: set room 3700 flags abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Value must be numeric.

<<20>>
```

</details>

### Step 187: `Harnessimp: set room 3700 sector 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 188: `Harnessimp: set room 3700 flags 8`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 189: `Harnessimp: set room 3700 bogusfield 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax:
  set room <location> <field> <value>
  Field being one of:
    flags sector

<<20>>
```

</details>

### Step 190: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to Mud School'
Area: 'mud school'
Vnum: 3700  Sector: 3  Light: 4  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Characters: monster nearby acolyte viewer lowgod harnessimp.
Objects:    pit pit.
Door: 0.  To: 3757.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the doorway into the Mud School Building.
Door: 2.  To: 3744.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: You see the one way door into the Arena of Mud School.
Door: 5.  To: 3001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the Temple of Midgaard.

<<20>>
```

</details>

### Step 191: `Harnessimp: set skill`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax:
  set skill <name> <spell or skill> <value>
  set skill <name> all <value>
   (use the name of the skill, not the number)

<<20>>
```

</details>

### Step 192: `Harnessimp: set skill viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax:
  set skill <name> <spell or skill> <value>
  set skill <name> all <value>
   (use the name of the skill, not the number)

<<20>>
```

</details>

### Step 193: `Harnessimp: set skill viewer dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax:
  set skill <name> <spell or skill> <value>
  set skill <name> all <value>
   (use the name of the skill, not the number)

<<20>>
```

</details>

### Step 194: `Harnessimp: set skill nosuchone dagger 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 195: `Harnessimp: set skill monster dagger 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 196: `Harnessimp: set skill viewer nosuchskill 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such skill or spell.

<<20>>
```

</details>

### Step 197: `Harnessimp: set skill viewer dagger abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Value must be numeric.

<<20>>
```

</details>

### Step 198: `Harnessimp: set skill viewer dagger 101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Value range is 0 to 100.

<<20>>
```

</details>

### Step 199: `Harnessimp: set skill viewer dagger 75`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 200: `Viewer: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (8 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger              75%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword               40%  whip                 1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 12 practice sessions left.

<<23>>
```

</details>

### Step 201: `Harnessimp: set spell viewer all 40`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 202: `Viewer: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (10 lines).

<details><summary>output</summary>

```text

Level  1: axe                 40%      dagger              40%
          flail               40%      mace                40%
          polearm             40%      shield block        40%
          spear               40%      sword               40%
          whip                40%      scrolls             40%
          staves              40%      wands               40%
          recall              40%

<<23>>
```

</details>

### Step 203: `Viewer: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<23>>
```

</details>

### Step 204: `Harnessimp: set room 3700 flags 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 205: `Harnessimp: set room 3700 sector 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 206: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 422, port 422.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 207: `Harnessimp: rngseed 1806`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1806.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 208: `Harnessimp: string`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 209: `Harnessimp: string char`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 210: `Harnessimp: string char viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 211: `Harnessimp: string char viewer title`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 212: `Harnessimp: string char nosuchone short A nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 213: `Harnessimp: string char viewer name Newname`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on PC's.

<<20>>
```

</details>

### Step 214: `Harnessimp: string char viewer title the Renamed`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 215: `Harnessimp: string char viewer short a strung viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 216: `Harnessimp: string char viewer long A strung viewer stands here.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 217: `Harnessimp: string char viewer description A viewer, strung by an imp.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 218: `Harnessimp: string char viewer spec spec_fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on PC's.

<<20>>
```

</details>

### Step 219: `Harnessimp: string mob monster name monster strung`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Harnessimp: string mob monster short the strung monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `Harnessimp: string mob monster long The strung monster is here.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 222: `Harnessimp: string mob monster desc A strung monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 223: `Harnessimp: string mob monster title the Monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 224: `Harnessimp: string mob monster spec spec_nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such spec fun.

<<20>>
```

</details>

### Step 225: `Harnessimp: string mob monster spec spec_fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 226: `Harnessimp: string mob monster bogusfield x`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 227: `Harnessimp: string obj nosuchthing short x`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nothing like that in heaven or earth.

<<20>>
```

</details>

### Step 228: `Harnessimp: string obj bag name bag strung`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 229: `Harnessimp: string obj bag short a strung bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 230: `Harnessimp: string obj bag long A strung bag lies here.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 231: `Harnessimp: string obj bag ed`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 232: `Harnessimp: string obj bag extended strung A strung extra description.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 233: `Harnessimp: string obj bag bogusfield x`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 234: `Harnessimp: string bogus viewer name x`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  string char <name> <field> <string>
    fields: name short long desc title spec
  string obj  <name> <field> <string>
    fields: name short long extended

<<20>>
```

</details>

### Step 235: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
The strung monster is here.
Nearby the Swordpupil is here.
(White Aura) An acolyte of Zump welcomes you to mud school.
Viewer the Renamed is here.
Lowgod the Supreme Master of War is here.

<<20>>
```

</details>

### Step 236: `Harnessimp: look strung`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A strung monster.The strung monster is in awful condition.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at the strung monster.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at the strung monster.

<<23>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at the strung monster.

<<20>>
```

</details>

### Step 237: `Harnessimp: stat mob strung`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: monster strung
Vnum: 3702  Format: new  Race: dragon  Group: 7  Sex: male  Room: 3700
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 16/250  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 13  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d3  Message:  claw
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Immune: summon charm
Vulnerable: magic
Form: edible biped mammal
Parts: head arms legs heart brains guts feet ears eyes tail claws
Master: (none)  Leader: (none)  Pet: (none)
Short description: the strung monster
Long  description: The strung monster is here.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 238: `Harnessimp: stat obj strung`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name(s): bag strung
Vnum: 3032  Format: new  Type: container  Resets: 1
Short description: a strung bag
Long description: A strung bag lies here.
Wear bits: take hold
Extra bits: magic
Number: 1/0  Weight: 12/12/12 (10th pounds)
Level: 9  Cost: 77  Condition: 0  Timer: 30
In room: 0  In object: (none)  Carried by: Harnessimp  Wear_loc: -1
Values: 50 7 3 4 5
Capacity: 50#  Maximum weight: 4#  flags: closable pickproof closed
Weight multiplier: 5%
Extra description keywords: 'strung'

<<20>>
```

</details>

### Step 239: `Viewer: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (9 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Nearby the Swordpupil
[ 1  Human War] Farer the Swordpupil
[ 1   Elf  Mag] Viewer the Renamed
[58  Human SUP] Lowgod the Supreme Master of War
[60  Human IMP] Harnessimp the Swordpupil

Players found: 5

<<23>>
```

</details>

### Step 240: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (14 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
The strung monster is here.
Nearby the Swordpupil is here.
(White Aura) An acolyte of Zump welcomes you to mud school.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<23>>
```

</details>

### Step 241: `Viewer: look monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer looks at the strung monster.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer looks at the strung monster.

<<31>>
```

</details>

#### Viewer

Same on both (3 lines).

<details><summary>output</summary>

```text
A strung monster.The strung monster is in awful condition.

<<23>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer looks at the strung monster.

<<20>>
```

</details>

### Step 242: `Harnessimp: rngstat`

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

### Step 243: `Harnessimp: rngseed 1807`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1807.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 244: `Harnessimp: flag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax:
  flag mob  <name> <field> <flags>
  flag char <name> <field> <flags>
  mob  flags: act,aff,off,imm,res,vuln,form,part
  char flags: plr,comm,aff,imm,res,vuln,
  +: add flag, -: remove flag, = set equal to
  otherwise flag toggles the flags listed.

<<20>>
```

</details>

### Step 245: `Harnessimp: flag mob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
What do you wish to set flags on?

<<20>>
```

</details>

### Step 246: `Harnessimp: flag mob monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You need to specify a flag to set.

<<20>>
```

</details>

### Step 247: `Harnessimp: flag mob monster act`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Which flags do you wish to change?

<<20>>
```

</details>

### Step 248: `Harnessimp: flag obj bag extra glow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 249: `Harnessimp: flag mob nosuchone act sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find them.

<<20>>
```

</details>

### Step 250: `Harnessimp: flag mob monster bogus sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That's not an acceptable flag.

<<20>>
```

</details>

### Step 251: `Harnessimp: flag mob monster act +aggressive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Which flags do you wish to change?

<<20>>
```

</details>

### Step 252: `Harnessimp: flag mob monster act + aggressive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The strung monster's claw scratches Nearby.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.

<<23>>
```

</details>

#### Nearby

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches you.
The strung monster is in awful condition.

<<19>>
```

</details>

### Step 253: `Harnessimp: flag mob monster act - aggressive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 254: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 255: `Harnessimp: flag mob monster act = sentinel scavenger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 256: `Harnessimp: flag mob monster act nosuchflag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That flag doesn't exist!

<<20>>
```

</details>

### Step 257: `Harnessimp: flag mob monster act scavenger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 258: `Harnessimp: flag mob monster aff + sanctuary`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Harnessimp: flag mob monster imm + fire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 260: `Harnessimp: flag mob monster res + cold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 261: `Harnessimp: flag mob monster vuln + light`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 262: `Harnessimp: flag mob monster form - edible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 263: `Harnessimp: flag mob monster parts + wings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 264: `Harnessimp: flag mob monster comm + quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Comm can't be set on NPCs.

<<20>>
```

</details>

### Step 265: `Harnessimp: flag mob monster plr + killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Use act for NPCs.

<<20>>
```

</details>

### Step 266: `Harnessimp: flag char viewer act + sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Use plr for PCs.

<<20>>
```

</details>

### Step 267: `Harnessimp: flag char viewer form + edible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Form can't be set on PCs.

<<20>>
```

</details>

### Step 268: `Harnessimp: flag char viewer parts + wings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Parts can't be set on PCs.

<<20>>
```

</details>

### Step 269: `Harnessimp: flag char viewer comm + quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 270: `Harnessimp: flag char viewer comm - quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 271: `Harnessimp: flag char viewer plr holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 272: `Harnessimp: flag char viewer aff + flying`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 273: `Harnessimp: stat mob monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: monster strung
Vnum: 3702  Format: new  Race: dragon  Group: 7  Sex: male  Room: 3700
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 16/250  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 13  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d3  Message:  claw
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Immune: summon charm fire
Resist: cold
Vulnerable: magic lightning
Form: biped mammal
Parts: head arms legs heart brains guts feet ears eyes wings tail claws
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the strung monster
Long  description: The strung monster is here.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 274: `Harnessimp: stat char viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Viewer
Vnum: 0  Format: pc  Race: elf  Group: 0  Sex: female  Room: 3700
Str: 17(17)  Int: 16(16)  Wis: 15(15)  Dex: 16(16)  Con: 17(17)
Hp: 23/500  Mana: 104/400  Move: 115/300  Practices: 12
Lv: 1  Class: mage  Align: -350  Gold: 123  Silver: 45  Exp: 1000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 3  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 19  Hunger: 39  Full: 28  Drunk: 4
Carry number: 5  Carry weight: 19
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player holy_light no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: a strung viewer
Long  description: A strung viewer stands here.

<<20>>
```

</details>

### Step 275: `Harnessimp: flag char viewer aff + invisible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 276: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
(White Aura) The strung monster is here.
Nearby the Swordpupil is here.
(White Aura) An acolyte of Zump welcomes you to mud school.
Lowgod the Supreme Master of War is here.

<<20>>
```

</details>

### Step 277: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 278: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Entrance to Mud School [Room 3700]
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
(White Aura) The strung monster is here.
Nearby the Swordpupil is here.
(White Aura) An acolyte of Zump welcomes you to mud school.
(Invis) Viewer the Renamed is here.
Lowgod the Supreme Master of War is here.

<<20>>
```

</details>

### Step 279: `Harnessimp: flag char viewer aff - invisible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 280: `Harnessimp: flag char viewer aff - flying`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 281: `Harnessimp: flag char viewer plr holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 282: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode off.

<<20>>
```

</details>

### Step 283: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
(White Aura) The strung monster is here.
Nearby the Swordpupil is here.
(White Aura) An acolyte of Zump welcomes you to mud school.
Viewer the Renamed is here.
Lowgod the Supreme Master of War is here.

<<20>>
```

</details>

### Step 284: `Harnessimp: stat char viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Viewer
Vnum: 0  Format: pc  Race: elf  Group: 0  Sex: female  Room: 3700
Str: 17(17)  Int: 16(16)  Wis: 15(15)  Dex: 16(16)  Con: 17(17)
Hp: 23/500  Mana: 104/400  Move: 115/300  Practices: 12
Lv: 1  Class: mage  Align: -350  Gold: 123  Silver: 45  Exp: 1000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 3  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 19  Hunger: 39  Full: 28  Drunk: 4
Carry number: 5  Carry weight: 19
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player holy_light no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a strung viewer
Long  description: A strung viewer stands here.

<<20>>
```

</details>

### Step 285: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (14 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
( 2) A pit for sacrifices is in front of the altar.
(White Aura) The strung monster is here.
Nearby the Swordpupil is here.
(White Aura) An acolyte of Zump welcomes you to mud school.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<23>>
```

</details>

### Step 286: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 458, port 458.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 287: `Harnessimp: rngseed 1808`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1808.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 288: `Harnessimp: echo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Local echo what?

<<20>>
```

</details>

### Step 289: `Harnessimp: echo A local echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
local> A local echo.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

A local echo.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A local echo.

<<23>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

A local echo.

<<19>>
```

</details>

### Step 290: `Harnessimp: gecho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Global echo what?

<<20>>
```

</details>

### Step 291: `Harnessimp: gecho A global echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> A global echo.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

A global echo.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A global echo.

<<23>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

A global echo.

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

A global echo.

<<19>>
```

</details>

### Step 292: `Harnessimp: zecho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Zone echo what?

<<20>>
```

</details>

### Step 293: `Harnessimp: zecho A zone echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
zone> A zone echo.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

A zone echo.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A zone echo.

<<23>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

A zone echo.

<<19>>
```

</details>

### Step 294: `Harnessimp: pecho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Personal echo what?

<<20>>
```

</details>

### Step 295: `Harnessimp: pecho viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Personal echo what?

<<20>>
```

</details>

### Step 296: `Harnessimp: pecho nosuchone Hello.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Target not found.

<<20>>
```

</details>

### Step 297: `Harnessimp: pecho viewer A personal echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> A personal echo.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A personal echo.

<<23>>
```

</details>

### Step 298: `Harnessimp: pecho lowgod A personal echo to a god.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> A personal echo to a god.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

A personal echo to a god.

<<31>>
```

</details>

### Step 299: `Harnessimp: pecho monster An echo to a mob.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> An echo to a mob.

<<20>>
```

</details>

### Step 300: `Lowgod: echo A lower local echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
local> A lower local echo.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
local> A lower local echo.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower local echo.

<<23>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower local echo.

<<19>>
```

</details>

### Step 301: `Lowgod: gecho A lower global echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

global> A lower global echo.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
global> A lower global echo.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower global echo.

<<23>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower global echo.

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower global echo.

<<19>>
```

</details>

### Step 302: `Lowgod: zecho A lower zone echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

zone> A lower zone echo.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
zone> A lower zone echo.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower zone echo.

<<23>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower zone echo.

<<19>>
```

</details>

### Step 303: `Lowgod: pecho harnessimp A lower personal echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

personal> A lower personal echo.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> A lower personal echo.

<<31>>
```

</details>

### Step 304: `Lowgod: pecho viewer A lower echo to a mortal.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> A lower echo to a mortal.

<<31>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

A lower echo to a mortal.

<<23>>
```

</details>

### Step 305: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 334, port 334.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 306: `Harnessimp: rngseed 1809`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1809.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 307: `Harnessimp: dump`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 308: `files: mem.dmp mob.dmp obj.dmp`

Passes: stock 0, port 0 (ran 0).

#### mem.dmp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>MobProt	 986 (  205088 bytes)
Mobs	2182 ( 1047360 bytes),  4 free (1920 bytes)
Pcdata	   5 (    2680 bytes),  0 free (0 bytes)
Descs	   5 (    8160 bytes),  0 free (0 bytes)
ObjProt	1265 (  151800 bytes)
Objs	2232 (  392832 bytes), 15 free (2640 bytes)
Affects	1072 (   34304 bytes),  0 free (0 bytes)
Rooms	3126 (  575184 bytes)
Exits	7320 (  234240 bytes)
</pre></td><td><pre>MobProt	 986
Mobs	2182
Pcdata	   5
Descs	   5
ObjProt	1265
Objs	2232
Affects	1072
Rooms	3126
Exits	7320
</pre></td></tr></table>

```diff
@@ hunk 308.1 (changed) allowed: PORT-DESIGN. Environment numbers: "neither are the byte sizes and free counts in `dump`'s mem.dmp". Stock db.c do_dump 2815-2893 writes each count with its C byte size, and some with a free count. @@
-MobProt	 986 (  205088 bytes)
-Mobs	2182 ( 1047360 bytes),  4 free (1920 bytes)
-Pcdata	   5 (    2680 bytes),  0 free (0 bytes)
-Descs	   5 (    8160 bytes),  0 free (0 bytes)
-ObjProt	1265 (  151800 bytes)
-Objs	2232 (  392832 bytes), 15 free (2640 bytes)
-Affects	1072 (   34304 bytes),  0 free (0 bytes)
-Rooms	3126 (  575184 bytes)
-Exits	7320 (  234240 bytes)
+MobProt	 986
+Mobs	2182
+Pcdata	   5
+Descs	   5
+ObjProt	1265
+Objs	2232
+Affects	1072
+Rooms	3126
+Exits	7320
```

#### mob.dmp

Same on both (990 lines).

<details><summary>output</summary>

```text

Mobile Analysis
---------------
#101    8 active   0 killed     a smurf
#102    3 active   0 killed     a smurf
#103    1 active   0 killed     Brainy Smurf
#104    1 active   0 killed     Handy Smurf
#105    1 active   0 killed     Sleepy Smurf
#106    1 active   0 killed     Hefty Smurf
#107    1 active   0 killed     Grumpy Smurf
#108    1 active   0 killed     Jokey Smurf
#109    1 active   0 killed     Smurfette
#110    1 active   0 killed     Papa Smurf
#111    1 active   0 killed     Gargamel
#112    1 active   0 killed     Azreal
#300    1 active   0 killed     Aruncus the Druid
#301    1 active   0 killed     Sorbus the Hermit
#303    2 active   0 killed     the citizen
#304    2 active   0 killed     the citizen
#305    1 active   0 killed     Shudde-M'ell
#306    1 active   0 killed     Luxan
#308    1 active   0 killed     the Innkeeper
#309    5 active   0 killed     the cute rabbit
#350    1 active   0 killed     the pet dragon
#600    8 active   0 killed     the Ofcol cityguard
#601    1 active   0 killed     Marshall Diana
#602    1 active   0 killed     Captain Derrick
#603    1 active   0 killed     Captain Jacklyn
#604    1 active   0 killed     Jim the Blacksmith
#605    1 active   0 killed     Sam
#606    1 active   0 killed     Madam Tracy
#607    1 active   0 killed     Marty
#608    1 active   0 killed     Farmer Elizabeth
#609    1 active   0 killed     Granny Jenkins
#610    1 active   0 killed     Jack
#611    1 active   0 killed     Farmer Sara
#612    4 active   0 killed     a hen
#613    3 active   0 killed     the cow
#614    2 active   0 killed     the cow
#615    4 active   0 killed     the young horse
#616    4 active   0 killed     the pig
#617    3 active   0 killed     the citizen
#618    3 active   0 killed     the citizen
#619    2 active   0 killed     the boy
#620    2 active   0 killed     the girl
#621    3 active   0 killed     the maid
#622    1 active   0 killed     Nyles the Bartender
#623    3 active   0 killed     the Ofcol cityguard
#624    1 active   0 killed     a bard
#625    2 active   0 killed     a servant
#626    2 active   0 killed     a squire
#627    1 active   0 killed     a page
#628    1 active   0 killed     the Priestess of Ofcol
#629    1 active   0 killed     Chaplain Jerrold
#630    3 active   0 killed     a Dragonlord
#631    1 active   0 killed     The Ancient Gold Dragon
#632    2 active   0 killed     an attendant of the dragon
#633    3 active   0 killed     a Dragonknight
#634    3 active   0 killed     the Ofcol cityguard
#901    1 active   0 killed     Zeus
#902    1 active   0 killed     Prometheus
#903    1 active   0 killed     Hermes
#904    1 active   0 killed     Poseidon
#905    1 active   0 killed     Apollo
#906    1 active   0 killed     Ares
#907    1 active   0 killed     Athena
#908    1 active   0 killed     Hephaestus
#909    2 active   0 killed     A Golden Maiden
#910    2 active   0 killed     A Soldier
#911    2 active   0 killed     an apprentice musician
#912    2 active   0 killed     A serving boy
#913    3 active   0 killed     A hound of war
#914    1 active   0 killed     Odin
#915    1 active   0 killed     Julius the Green Grocer
#916    1 active   0 killed     the Alchemist
#917    1 active   0 killed     Clive the Weapons Master
#918    1 active   0 killed     Samuel the Armourer
#919    1 active   0 killed     Ra the Sun God
#920    2 active   0 killed     a chimera
#921    1 active   0 killed     Hera
#922    2 active   0 killed     a roc
#923    7 active   0 killed     A citizen
#924    2 active   0 killed     a pegasus
#925    2 active   0 killed     A Cook
#926    1 active   0 killed     The Jailer
#1000   3 active   0 killed     A fairy dragon
#1001   1 active   0 killed     A griffin
#1100   1 active   0 killed     the Elven Wizard
#1101   1 active   0 killed     the Keeper of the Ring
#1102   1 active   0 killed     Farmer Gamgee
#1103   6 active   0 killed     a toddler
#1104   2 active   0 killed     a nursemaid
#1105   3 active   0 killed     a cow
#1106   5 active   0 killed     a pig
#1107   6 active   0 killed     a chicken
#1108   1 active   0 killed     a bull
#1109   4 active   0 killed     a horse
#1110   8 active   0 killed     a shiriff
#1111   4 active   0 killed     a shiriff
#1112   1 active   0 killed     the Thain
#1113   1 active   0 killed     the Innkeeper
#1114   1 active   0 killed     the Miller
#1115   6 active   0 killed     the mill worker
#1116   1 active   0 killed     the elven warrior
#1117   1 active   0 killed     the dwarven prince
#1118   1 active   0 killed     the shopkeeper
#1119   1 active   0 killed     the grocer
#1120   1 active   0 killed     the blacksmith
#1121   1 active   0 killed     the battle master
#1122   9 active   0 killed     a halfling youth
#1123   5 active   0 killed     a seasoned adventurer
#1124   2 active   0 killed     a local gossip
#1125   1 active   0 killed     a halfling beauty
#1126   3 active   0 killed     a trainee
#1127   7 active   0 killed     a chic urbanite
#1128   4 active   0 killed     a country bumpkin
#1130   1 active   0 killed     the Innkeeper
#1131   1 active   0 killed     the receptionist
#1132   0 active   0 killed     a shiriff
#1200   1 active   0 killed     Heimdall
#1300   5 active   0 killed     a shadow guardian
#1301   1 active   0 killed     a lost adventurer
#1302   1 active   0 killed     Edgar
#1303   1 active   0 killed     the golem
#1304   6 active   0 killed     a mage
#1305   1 active   0 killed     Strick the bartender
#1306   1 active   0 killed     Tatorious
#1307   1 active   0 killed     Ezmerelda
#1308   1 active   0 killed     The cook's assistant
#1309   1 active   0 killed     The prisoner
#1310   1 active   0 killed     the Jailor
#1311   2 active   0 killed     a broom
#1312   7 active   0 killed     a pair of disembodied hands
#1313   5 active   0 killed     a pair of disembodied eyes
#1314   1 active   0 killed     the mage
#1315   2 active   0 killed     a young apprentice magic user
#1316   2 active   0 killed     a young apprentice
#1317   2 active   0 killed     a young apprentice
#1318   3 active   0 killed     A young apprentice
#1319   1 active   0 killed     a small kitten
#1320   4 active   0 killed     a student
#1321   1 active   0 killed     an instructor of magic
#1322   4 active   0 killed     a student of spells
#1323   1 active   0 killed     a spell teacher
#1324   3 active   0 killed     a student of spells
#1325   1 active   0 killed     a wizard
#1326   3 active   0 killed     a young mage
#1327   1 active   0 killed     the battle mistress
#1328   1 active   0 killed     a spell teacher
#1329   1 active   0 killed     an aged wizard
#1330   1 active   0 killed     a scribe
#1331   2 active   0 killed     a scribe
#1332   1 active   0 killed     the master scribe
#1333   1 active   0 killed     the scribe's assistant
#1334   1 active   0 killed     the Enchanter
#1335   1 active   0 killed     a dancing sword
#1336   1 active   0 killed     the Mad Alchemist
#1337   1 active   0 killed     the master summoner
#1338   1 active   0 killed     the master charmer
#1339   5 active   0 killed     a wooden golem
#1340   1 active   0 killed     the master spell binder
#1341   1 active   0 killed     the golem maker
#1342   1 active   0 killed     a granite golem
#1343   1 active   0 killed     a bronze golem
#1344   1 active   0 killed     a flesh golem
#1345   1 active   0 killed     a cloth golem
#1346   1 active   0 killed     an adamantite golem
#1347   1 active   0 killed     a clay golem
#1348   1 active   0 killed     the master of illusions
#1349   1 active   0 killed     the Necromancer
#1350   2 active   0 killed     an animated skeleton
#1351   1 active   0 killed     an undead giant
#1352   3 active   0 killed     an ugly witch
#1353   1 active   0 killed     the Librarian
#1354   1 active   0 killed     the master's apprentice
#1355   1 active   0 killed     a grey cat
#1356   1 active   0 killed     the master of Neutrality
#1357   1 active   0 killed     a black robed apprentice
#1358   1 active   0 killed     a black cat
#1359   1 active   0 killed     the master of the black robes
#1360   1 active   0 killed     a white robed apprentice
#1361   1 active   0 killed     a white cat
#1362   1 active   0 killed     The master of goodness
#1363   1 active   0 killed     A calico cat
#1364   1 active   0 killed     The Grand Mistress
#1365   0 active   0 killed     a wizard
#1500   3 active   0 killed     a gnome child
#1501   3 active   0 killed     a gnome woman
#1502   3 active   0 killed     a gnome man
#1503   3 active   0 killed     a gnome scientist
#1504   5 active   0 killed     a gnome guard
#1505   1 active   0 killed     the chief gnome
#1507   1 active   0 killed     a small troll
#1508   2 active   0 killed     a field mouse
#1509   1 active   0 killed     a rat
#1510   1 active   0 killed     a large rat
#1511   1 active   0 killed     a giant rat
#1512   1 active   0 killed     the troll
#1513   5 active   0 killed     a black bat
#1514   5 active   0 killed     the zombie gnome
#1515   1 active   0 killed     the fire bat
#1516   0 active   0 killed     the hobgoblin guard
#1517  12 active   0 killed     the hobgoblin soldier
#1518   5 active   0 killed     the hobgoblin bodyguard
#1519   1 active   0 killed     the king of the hobgoblins
#1520   3 active   0 killed     a hobgoblin miner
#1521   1 active   0 killed     the treasurer
#1522   3 active   0 killed     a gnome prisoner
#1523   2 active   0 killed     a human prisoner
#1524   1 active   0 killed     a hermit
#1526   1 active   0 killed     the cook
#1601   4 active   0 killed     a killer frog
#1602   6 active   0 killed     the stone gargoyle
#1603   3 active   0 killed     an angry gargoyle
#1604   4 active   0 killed     the elite gargoyle
#1605   1 active   0 killed     the gargoyle shaman
#1606   1 active   0 killed     a carnivorous plant
#1607   1 active   0 killed     a gruesome ogre
#1608   1 active   0 killed     a shadow
#1609   1 active   0 killed     an evil wight
#1610   2 active   0 killed     A burly minotaur
#1612   1 active   0 killed     the savage minotaur
#1613   1 active   0 killed     the captain
#1614   1 active   0 killed     the black pudding
#1615   1 active   0 killed     a lesser golem
#1616   1 active   0 killed     the ancient wyvern
#1617   1 active   0 killed     the spectre
#1702   2 active   0 killed     a trapper
#1704   2 active   0 killed     a hunter
#1706   1 active   0 killed     a ranger
#1707   0 active   0 killed     a ranger leader
#1708   0 active   0 killed     the Lord of the Rangers
#1710   3 active   0 killed     a centaur
#1711   2 active   0 killed     a centaur
#1712   3 active   0 killed     an old centaur
#1714   3 active   0 killed     an elder centaur
#1715   2 active   0 killed     a centaur guard
#1716   1 active   0 killed     the centaur chief
#1720   0 active   0 killed     a displacer beast
#2001   3 active   0 killed     a bat
#2002   8 active   0 killed     a templar page
#2003   2 active   0 killed     a spelunker
#2004   4 active   0 killed     a graverobber
#2005   9 active   0 killed     some mist
#2006   7 active   0 killed     It
#2007   4 active   0 killed     a skeleton
#2008  12 active   0 killed     a templar
#2009   2 active   0 killed     a mysterious wraith
#2010   5 active   0 killed     the templar officer
#2011   4 active   0 killed     zombie
#2012   1 active   0 killed     the shadow
#2013   1 active   0 killed     The vampire
#2014   1 active   0 killed     the evil necromancer
#2015   1 active   0 killed     the grand templar
#2016   1 active   0 killed     the prism dragon
#2017   1 active   0 killed     The DarkenBeast
#2101  25 active   0 killed     a troll gang member
#2102  25 active   0 killed     an ogre gang member
#2103   1 active   0 killed     the Troll gang leader
#2104   5 active   0 killed     a bruiser
#2105   5 active   0 killed     a doll
#2106  10 active   0 killed     a patrolman
#2107   3 active   0 killed     a vandal
#2108   8 active   0 killed     a pitbull
#2109   3 active   0 killed     a punk
#2110   1 active   0 killed     the Ogre gang leader
#2111   5 active   0 killed     a thug
#2200  12 active   0 killed     the dragon hatchling
#2201   5 active   0 killed     the Draconian
#2202   1 active   0 killed     the dragon master
#2203   1 active   0 killed     a powerful mage
#2204   1 active   0 killed     the holy Draconian
#2205   1 active   0 killed     the Draconian King
#2206   4 active   0 killed     a concubine
#2207   6 active   0 killed     A bodyguard
#2220   1 active   0 killed     Tiamat
#2221   1 active   0 killed     the Great Red Dragon
#2222   1 active   0 killed     the Great Black Dragon
#2223   1 active   0 killed     the Great White Dragon
#2225   1 active   0 killed     the Ancient Green Dragon
#2226   1 active   0 killed     a large hydra
#2227   3 active   0 killed     A human slave
#2240   8 active   0 killed     a Draconian zombie
#2241   1 active   0 killed     the phase dragon
#2242   3 active   0 killed     the draconian fool
#2243   1 active   0 killed     the Draconian Queen
#2300   1 active   0 killed     the Dark Ethereal Knight
#2301   1 active   0 killed     the Old Treant
#2302   1 active   0 killed     the Cave Dweller
#2303   4 active   0 killed     the Rock Toad
#2304   1 active   0 killed     the Weeping Willow
#2305   3 active   0 killed     the Mistling
#2306   1 active   0 killed     the Swamp Wraith
#2307   5 active   0 killed     the Ogre Villager
#2308   4 active   0 killed     the Ogre Warrior
#2309   4 active   0 killed     the Ogre Guard
#2310   1 active   0 killed     The Ogre Shaman
#2311   1 active   0 killed     the Ogre Chieftain
#2312   3 active   0 killed     the Plains Barbarian
#2313   3 active   0 killed     the White Yeti
#2314   3 active   0 killed     the Ice Worm
#2315   5 active   0 killed     the Minotaur Citizen
#2316   3 active   0 killed     the Minotaur Guard
#2317   3 active   0 killed     the Minotaur Warrior
#2318   1 active   0 killed     the Minotaur Gatekeeper
#2319   2 active   0 killed     the High Minotaur Guard
#2320   2 active   0 killed     the Royal Minotaur Guard
#2321   2 active   0 killed     the Elite Minotaur Guard
#2322   5 active   0 killed     the Harem Girl
#2323   1 active   0 killed     the Minotaur Butler
#2324   1 active   0 killed     the Minotaur Ring-Keeper
#2325   1 active   0 killed     Gorak
#2326   1 active   0 killed     Darkoth
#2327   1 active   0 killed     Tyrgoth
#2328   1 active   0 killed     Amyrok
#2329   1 active   0 killed     Sumaron
#2330   1 active   0 killed     Nasturn
#2331   1 active   0 killed     Belrak
#2332   1 active   0 killed     Dorgar
#2333   1 active   0 killed     Mahn-Tor
#2800   2 active   0 killed     the guardian beast
#2801   2 active   0 killed     the young troll
#2802   1 active   0 killed     the medium troll
#2803   4 active   0 killed     a baby troll
#2804   1 active   0 killed     the giant troll
#2805   1 active   0 killed     the large female troll
#2806   5 active   0 killed     a fat worm
#2807   1 active   0 killed     the roving beast
#2808   1 active   0 killed     the medium troll
#3000   1 active   0 killed     the wizard
#3001   1 active   0 killed     the baker
#3002   1 active   0 killed     the grocer
#3003   1 active   0 killed     the weaponsmith
#3004   1 active   0 killed     the armourer
#3005   2 active   0 killed     the thief
#3006   1 active   0 killed     the captain
#3007   1 active   0 killed     the sailor
#3008   1 active   0 killed     the pet shop boy
#3009   1 active   0 killed     the jeweller
#3010   1 active   0 killed     the leather worker
#3011   1 active   0 killed     Hassan
#3012   1 active   0 killed     the healer
#3020   1 active   0 killed     the guildmaster
#3021   1 active   0 killed     the guildmaster
#3022   1 active   0 killed     the guildmaster
#3023   1 active   0 killed     the guildmaster
#3024   1 active   0 killed     the sorcerer
#3025   1 active   0 killed     the knight templar
#3026   1 active   0 killed     the assassin
#3027   1 active   0 killed     the knight
#3040   1 active   0 killed     the bartender
#3041   0 active   0 killed     the waiter
#3042   1 active   0 killed     the waiter
#3043   1 active   0 killed     the waiter
#3044   1 active   0 killed     the waiter
#3045   1 active   0 killed     the waiter
#3046   1 active   0 killed     Filthy
#3060  11 active   0 killed     the cityguard
#3061   1 active   0 killed     the janitor
#3062   4 active   0 killed     the beastly fido
#3063   1 active   0 killed     the vagabond
#3064   1 active   0 killed     the drunk
#3065   2 active   0 killed     the beggar
#3066   1 active   0 killed     an alley cat
#3067   2 active   0 killed     the cityguard
#3068   2 active   0 killed     the cityguard
#3069   4 active   0 killed     the cityguard
#3070   1 active   0 killed     the ancient potion-brewer
#3071   2 active   0 killed     the cityguard
#3072   1 active   0 killed     the cityguard
#3090   1 active   0 killed     the kitten
#3091   1 active   0 killed     the puppy
#3092   1 active   0 killed     the beagle
#3093   1 active   0 killed     the rottweiler
#3094   1 active   0 killed     the wolf
#3095   1 active   0 killed     the eagle
#3096   1 active   0 killed     the lion
#3097   1 active   0 killed     the tiger
#3100   1 active   0 killed     the maid
#3120   1 active   0 killed     the sexton
#3121   1 active   0 killed     the swan
#3122   1 active   0 killed     the duckling
#3123   1 active   0 killed     the sparrow
#3124   2 active   0 killed     the duck
#3140   1 active   0 killed     the captain
#3141   4 active   0 killed     the cityguard
#3142   1 active   0 killed     the secretary
#3143   1 active   0 killed     the mayor
#3144   1 active   0 killed     the town crier
#3150   1 active   0 killed     Esme
#3160   1 active   0 killed     Melancholy
#3161   1 active   0 killed     Lister
#3162   1 active   0 killed     Otho the Changer
#3163   1 active   0 killed     the thief
#3400   4 active   0 killed     the bony skeleton
#3401   7 active   0 killed     the undead zombie
#3402   5 active   0 killed     The ghoul
#3403   1 active   0 killed     The wraith
#3404   1 active   0 killed     The guardian vampire
#3405   1 active   0 killed     the priest
#3406   3 active   0 killed     the Mi-Go
#3407   4 active   0 killed     The nightgaunt
#3408   1 active   0 killed     The hunting horror
#3409   4 active   0 killed     some cave weeds
#3410   1 active   0 killed     Snapper Joe
#3411   1 active   0 killed     The X-ist flesh eater
#3412   1 active   0 killed     the spirit of King Crotus
#3413   5 active   0 killed     the rock slug
#3414   1 active   0 killed     The mad etcher
#3415   1 active   0 killed     The spectral etcher's wife
#3416   4 active   0 killed     The half-decomposed body
#3500   2 active   0 killed     the wyvern
#3501   6 active   0 killed     the goblin
#3502   1 active   0 killed     the small boy
#3503   1 active   0 killed     the Innkeeper
#3504   1 active   0 killed     the bard
#3505   2 active   0 killed     the dark horseman
#3506   2 active   0 killed     the goblin lieutenant
#3507   1 active   0 killed     the goblin leader
#3600   1 active   0 killed     Henry the Gardener
#3601   1 active   0 killed     the rotting zombie
#3602   1 active   0 killed     the ghastly ghoul
#3603   4 active   0 killed     a dusty skeleton
#3604   4 active   0 killed     a dusty skeleton
#3605   3 active   0 killed     the rotting zombie
#3700   2 active   0 killed     the acolyte of Zump
#3701   1 active   0 killed     the blob
#3702   2 active   0 killed     the monster
#3703   1 active   0 killed     the wimpy monster
#3704   1 active   0 killed     the aggressive monster
#3705   1 active   0 killed     the wimpy aggressive monster
#3706   1 active   0 killed     the big creature
#3707   1 active   0 killed     the adept of Satin
#3708   1 active   0 killed     the adept of Alander
#3709   2 active   0 killed     the rabbit
#3710   2 active   0 killed     the lizard
#3711   2 active   0 killed     the boar
#3712   2 active   0 killed     the fox
#3713   2 active   0 killed     the snail
#3714   1 active   0 killed     the beast
#3715   2 active   0 killed     the bear
#3716   2 active   0 killed     the wolf
#3717   1 active   0 killed     the adept of Selene
#3718   1 active   0 killed     the adept of Furey
#3719   1 active   0 killed     the priest of Circe
#3720   1 active   0 killed     the diploma beast
#4000   1 active   0 killed     the huge python
#4001   2 active   0 killed     the garter snake
#4002   3 active   0 killed     the centipede
#4003   3 active   0 killed     the kobold
#4004   2 active   0 killed     the orc
#4005   1 active   0 killed     the large orc
#4050   1 active   0 killed     the warrior
#4051   4 active   0 killed     the warrior
#4052   3 active   0 killed     the hobgoblin
#4053   2 active   0 killed     the snake
#4054   3 active   0 killed     the centipede
#4055   2 active   0 killed     the large hobgoblin
#4056   2 active   0 killed     the orc
#4057   1 active   0 killed     the mountain lion
#4058   1 active   0 killed     the hill giant
#4100   1 active   0 killed     the Mage
#4101   1 active   0 killed     the troll
#4102   3 active   0 killed     the guardian snake
#4103   1 active   0 killed     the thief
#4104   1 active   0 killed     the orc
#4105   1 active   0 killed     a centipede
#4106   1 active   0 killed     the Warrior
#4107   1 active   0 killed     the green kobold
#4150   2 active   0 killed     the blue bat
#4151   2 active   0 killed     the red bat
#4152   2 active   0 killed     the green bat
#4153   2 active   0 killed     the white bat
#4154   2 active   0 killed     the black bat
#4155   1 active   0 killed     the thief
#4156   1 active   0 killed     the troll
#4157   2 active   0 killed     the Mage
#4158   2 active   0 killed     the snake
#4159   2 active   0 killed     the small troll
#4160   2 active   0 killed     the orc
#5000   3 active   0 killed     The dervish
#5001   1 active   0 killed     The dervish
#5002   1 active   0 killed     The coral snake
#5003   1 active   0 killed     The small scorpion
#5004   1 active   0 killed     The giant, purple sand worm
#5005   1 active   0 killed     the brass dragon
#5006   1 active   0 killed     The nomad leader
#5007   1 active   0 killed     The nomad commander
#5008   1 active   0 killed     The nomad warrior
#5009   1 active   0 killed     The slave
#5010   1 active   0 killed     The dracolich
#5011   1 active   0 killed     The drider
#5012   1 active   0 killed     The dark dwarf
#5013   1 active   0 killed     the myconoid
#5014   1 active   0 killed     The myconoid shaman
#5015   4 active   0 killed     The dustdigger
#5017   1 active   0 killed     The rabid camel
#5100   1 active   0 killed     the goblin slave
#5101   2 active   0 killed     the drow commoner
#5102   4 active   0 killed     the drow warrior noble
#5103   4 active   0 killed     the drow mage noble
#5104   4 active   0 killed     the drow priestess
#5105   3 active   0 killed     The drow master
#5106   2 active   0 killed     The weapons master
#5107   3 active   0 killed     the matron mother
#5108   1 active   0 killed     the matron mother
#5109   1 active   0 killed     the yochlol
#5110   2 active   0 killed     the drow guard
#5111   2 active   0 killed     the drow scout
#5200   1 active   0 killed     The mighty beholder
#5201  12 active   0 killed     The lamia
#5202   1 active   0 killed     The mimic
#5203   1 active   0 killed     The mimic
#5204   1 active   0 killed     The mimic
#5205   1 active   0 killed     The mimic
#5206   1 active   0 killed     The mimic
#5207   4 active   0 killed     The horned lizard
#5208   4 active   0 killed     The stone golem
#5300   1 active   0 killed     the baby beholder
#5301  20 active   0 killed     the pet lamia
#5302   9 active   0 killed     a citizen of Thalos
#5303  11 active   0 killed     an imperial cityguard
#5304   9 active   0 killed     a female citizen of Thalos
#5305   1 active   0 killed     Gordon the Brave
#5306   1 active   0 killed     the fanatic priest
#5307   1 active   0 killed     the priest of Thalos
#5308   4 active   0 killed     the stone golem
#5309   1 active   0 killed     the mayor of Thalos
#5310   1 active   0 killed     Dan the Barkeep
#5311   1 active   0 killed     George the Butcher
#5312   1 active   0 killed     Farmer Betty
#5313   1 active   0 killed     Thaellor the dwarf
#5314   1 active   0 killed     Ben the Smith
#5315   1 active   0 killed     the librarian
#5316   1 active   0 killed     a young scholar
#5317   1 active   0 killed     an old wizard
#5318   1 active   0 killed     a beautiful masseuse
#5319   1 active   0 killed     a man
#5320   3 active   0 killed     An imperial cityguard
#5321   2 active   0 killed     an imperial cityguard
#5322   1 active   0 killed     a doe
#5323   2 active   0 killed     a deer
#5324   1 active   0 killed     a stag
#5325   1 active   0 killed     a small bunny
#5326   2 active   0 killed     a harmless snake
#5327   2 active   0 killed     a druid
#5328   2 active   0 killed     a druidess
#5329   2 active   0 killed     bard of Thalos
#5330   1 active   0 killed     bard of Thalos
#5331   1 active   0 killed     the cityguard
#5332   1 active   0 killed     the janitor
#5333   1 active   0 killed     the beastly fido
#5334   1 active   0 killed     the cityguard
#6000   1 active   0 killed     John the Lumberjack
#6002   1 active   0 killed     the brown bear
#6003   0 active   0 killed     the ferocious rabbit
#6004   1 active   0 killed     the fallow deer
#6005   1 active   0 killed     the brown fox
#6100   2 active   0 killed     the vicious warg
#6101   2 active   0 killed     the ferocious warg
#6102   4 active   0 killed     the large, grey wolf
#6103   4 active   0 killed     the large, black wolf
#6112   1 active   0 killed     the huge, green dragon
#6115   1 active   0 killed     Shargugh
#6116   1 active   0 killed     the elder druid
#6301   4 active   0 killed     the young spider
#6302   1 active   0 killed     Yevaud
#6303   1 active   0 killed     the Wolf Spider
#6304   1 active   0 killed     the orc
#6305   1 active   0 killed     the Queen Wasp
#6306   3 active   0 killed     the drone spider
#6307   2 active   0 killed     the ethereal spider
#6308   5 active   0 killed     the slave of Arachnos
#6309   1 active   0 killed     the quasit
#6310   1 active   0 killed     the Bird Spider
#6311   1 active   0 killed     the Hermit
#6312   1 active   0 killed     the Donjonkeeper
#6313   1 active   0 killed     The guardian
#6314   1 active   0 killed     Arachnos
#6315   1 active   0 killed     the Ki-Rin
#6316   1 active   0 killed     the young dragon wormkin
#6317   1 active   0 killed     the medium dragon wormkin
#6318   3 active   0 killed     the huge, poisonous spider
#6319   1 active   0 killed     the Queen Spider
#6500  10 active   0 killed     the dwarven guard
#6501   3 active   0 killed     the dwarven worker
#6502   2 active   0 killed     the wraith
#6503   1 active   0 killed     the storekeeper
#6504   1 active   0 killed     the baker
#6505   2 active   0 killed     the giant lizard
#6506   1 active   0 killed     the giant
#6507   3 active   0 killed     the dwarven miner
#6508   1 active   0 killed     the dwarven mine leader
#6509   1 active   0 killed     the dwarven doctor
#6510   2 active   0 killed     the dwarven peon
#6511   6 active   0 killed     the dwarf
#6512   2 active   0 killed     the unwanted son
#6513   2 active   0 killed     the unwanted daughter
#6514   2 active   0 killed     the barracks guard
#6515   2 active   0 killed     the man in waiting
#6516   1 active   0 killed     the mazekeeper
#6517   2 active   0 killed     the giant snake
#6600   7 active   0 killed     the dwarven youth
#6601   2 active   0 killed     a teddy bear
#6602   2 active   0 killed     a raggedy anne doll
#6603   4 active   0 killed     a toy soldier
#6604   2 active   0 killed     the ugly bear
#6605   3 active   0 killed     an old doll
#6606   2 active   0 killed     the nanny
#6607   1 active   0 killed     the armed guard
#6608   1 active   0 killed     the spoiled brat
#7000   6 active   0 killed     the horrifying mudmonster
#7001   4 active   0 killed     the small bat
#7002   4 active   0 killed     the great sewer rat
#7003   6 active   0 killed     the small spider
#7004   1 active   0 killed     the giant earth beetle
#7005   3 active   0 killed     the maggot
#7006   3 active   0 killed     the slithering snake
#7007   1 active   0 killed     the evil wanderer
#7008   1 active   0 killed     the homonculus
#7010   1 active   0 killed     the evil chreffn
#7011   1 active   0 killed     the shadowy morkoth
#7013   3 active   0 killed     the horrifying mudmonster
#7040   1 active   0 killed     the red dragon
#7041   1 active   0 killed     the sea hag
#7042   1 active   0 killed     the guardian naga
#7043   1 active   0 killed     the scaled basilisk
#7044   1 active   0 killed     the lemure blob
#7045   1 active   0 killed     Jones
#7046   1 active   0 killed     Herald
#7200   1 active   0 killed     the master mindflayer
#7201   1 active   0 killed     the senior mindflayer
#7202   2 active   0 killed     the junior mindflayer
#7203   9 active   0 killed     the ugly wererat
#7204   1 active   0 killed     the gigantic rat
#7700   1 active   0 killed     The Astral Guardian
#7701   2 active   0 killed     A pitch-black nightmare
#7702   1 active   0 killed     An evil night hag
#7703   4 active   0 killed     An invisible stalker
#7704  10 active   0 killed     A poor soulless being
#7705   4 active   0 killed     A githyanki hunter
#7706   2 active   0 killed     A githyanki warrior
#7707   4 active   0 killed     A githyanki guardian
#7708   2 active   0 killed     A githyanki knight
#7709   2 active   0 killed     A githyanki protector
#7710   2 active   0 killed     An evil gish
#7711   6 active   0 killed     An evil gish
#7712   4 active   0 killed     A warlock of the Gith
#7713   1 active   0 killed     The lich-queen
#7714   1 active   0 killed     Lord Gith
#7715   3 active   0 killed     An insubstantial ghost
#7716   1 active   0 killed     An imprisoned githzerai
#7717   1 active   0 killed     A tortured mindflayer prisoner
#7718   1 active   0 killed     The enslaved red dragon
#7719   6 active   0 killed     A massive blast of fire
#7800   6 active   0 killed     a cooshee
#7801   6 active   0 killed     a valley elf
#7802   6 active   0 killed     a valley elf
#7803   4 active   0 killed     a valley elf sentry
#7804   4 active   0 killed     a valley elf sentry
#7805   5 active   0 killed     a valley elf scout
#7806   5 active   0 killed     a valley elf
#7807   1 active   0 killed     a valley elf elder
#7808   1 active   0 killed     a valley elf elder
#7809   1 active   0 killed     the pyrohydra
#7810   1 active   0 killed     an old hermit
#7811   1 active   0 killed     Talemon
#7812   1 active   0 killed     the guardian daemon
#7813   3 active   0 killed     a wolf
#7814   3 active   0 killed     an antelope
#7900   1 active   0 killed     the Grand Knight of paladins
#8000   4 active   0 killed     a juve
#8001   3 active   0 killed     a punk
#8002   2 active   0 killed     a Futsie
#8003   2 active   0 killed     a Citi-Def Militiaman
#8004   3 active   0 killed     a dunk
#8005   3 active   0 killed     a tap
#8006   3 active   0 killed     a rookie judge
#8007   1 active   0 killed     Wallaby Gleep
#8008   1 active   0 killed     Pinkerton Throt
#8009   1 active   0 killed     Ernie Ramirez
#8010   1 active   0 killed     Judge Eckersely
#8011   1 active   0 killed     Judge Beddows
#8012   2 active   0 killed     a bite fighter
#8301   2 active   0 killed     a swamp troll
#8302   3 active   0 killed     a green troll
#8303   3 active   0 killed     an ogre
#8304   1 active   0 killed     the Swamp Thing
#8305   1 active   0 killed     a gnoll
#8306   2 active   0 killed     a huge hairy beast
#8307   2 active   0 killed     a rather small beast
#8308   1 active   0 killed     the Will-O-Wisp
#8309   2 active   0 killed     the monstrous snake
#8310   2 active   0 killed     a large snake
#8312   2 active   0 killed     the Marsh Hag
#8313   1 active   0 killed     a Death Slaad
#8314   6 active   0 killed     a marsh wolf
#8318   2 active   0 killed     a shambling mound
#8319   0 active   0 killed     the orc shaman
#8320   5 active   0 killed     a marsh giant
#8321   2 active   0 killed     a gargoyle
#8600   1 active   0 killed     the keeper
#8700   4 active   0 killed     A horrible asp
#8701   2 active   0 killed     A hooded cobra snake
#8702   3 active   0 killed     A wily little mongoose
#8703   6 active   0 killed     A pyramid watcher
#8704   6 active   0 killed     A tomb thief
#8705   1 active   0 killed     Ali Baba
#8706   1 active   0 killed     The magic carpet
#8707   4 active   0 killed     A mummy
#8708   4 active   0 killed     A sandman
#8709   1 active   0 killed     The efreeti
#8710   1 active   0 killed     A caryatid
#8711   1 active   0 killed     The djinn
#8712   3 active   0 killed     A hieracosphinx
#8713   2 active   0 killed     A gynosphinx
#8714   2 active   0 killed     A criosphinx
#8715   1 active   0 killed     An androsphinx
#8716   1 active   0 killed     The great sphinx
#8717   1 active   0 killed     Ramses the Damned
#8900   1 active   0 killed     The Hierophant
#8901   1 active   0 killed     The Hierophant
#8902   1 active   0 killed     an elder druid
#8903   1 active   0 killed     an elder druidess
#8904   1 active   0 killed     a doe
#8905   1 active   0 killed     a deer
#8906   1 active   0 killed     a stag
#8907   2 active   0 killed     a small bunny
#8908   1 active   0 killed     a harmless snake
#8909   2 active   0 killed     a druid
#8910   2 active   0 killed     a druidess
#9000   5 active   0 killed     the tridrone
#9001   3 active   0 killed     the quadrone
#9002   6 active   0 killed     the pentadrone
#9003   1 active   0 killed     the decaton
#9004   1 active   0 killed     the nonaton
#9005   4 active   0 killed     the octon
#9006   2 active   0 killed     the septon
#9007   8 active   0 killed     the hexton
#9008   4 active   0 killed     the quinton
#9009   4 active   0 killed     the tertian
#9010   4 active   0 killed     secundus
#9011   1 active   0 killed     Primus
#9101  35 active   0 killed     the screaming, filthy harpy
#9102   2 active   0 killed     the screaming harpy leader
#9103   5 active   0 killed     the ghostly air elemental
#9104   2 active   0 killed     the mysterious efreeti
#9105   1 active   0 killed     the gigantic roc
#9106   1 active   0 killed     the gigantic roc
#9107   1 active   0 killed     the ugly, wicked witch
#9201   3 active   0 killed     the mountain climber
#9202   0 active   0 killed     the cyclops
#9203   7 active   0 killed     a tiny elemental
#9204   1 active   0 killed     the elemental guardian
#9205   6 active   0 killed     a small elemental
#9206   4 active   0 killed     a medium elemental
#9207   5 active   0 killed     a large elemental
#9208   1 active   0 killed     the Earth Ruler
#9209   1 active   0 killed     the Fire Ruler
#9210   1 active   0 killed     The Air Ruler
#9211   1 active   0 killed     The Lightning Ruler
#9212   1 active   0 killed     The Water Ruler
#9214   8 active   0 killed     a puddle
#9215   6 active   0 killed     a flame
#9216   4 active   0 killed     a small snowflake
#9217   8 active   0 killed     a small rock
#9218   8 active   0 killed     a small spark
#9219   4 active   0 killed     a small blob of acid
#9220   4 active   0 killed     a lava beast
#9221   4 active   0 killed     a mud monster
#9222   4 active   0 killed     an elemental mist
#9223   4 active   0 killed     a particle
#9224   4 active   0 killed     a dust cloud
#9225   8 active   0 killed     an eddie
#9226   1 active   0 killed     the Blue Flame
#9227   1 active   0 killed     the Magneto
#9228   1 active   0 killed     the Ice Bandit
#9229   1 active   0 killed     the Rock Monster
#9230   1 active   0 killed     the Hurricane
#9231   2 active   0 killed     an elemental magician
#9232   2 active   0 killed     a rainbow warrior
#9233   3 active   0 killed     an illusionist
#9234   2 active   0 killed     an alchemist
#9235   2 active   0 killed     a baby rainbow dragon
#9236   7 active   0 killed     a little imp
#9237   0 active   0 killed     a HUGE elemental
#9238   1 active   0 killed     the elixir vendor
#9301   3 active   0 killed     a poor mudder
#9302   9 active   0 killed     a beautiful star
#9303   5 active   0 killed     a young nebula
#9304   4 active   0 killed     a speedy comet
#9305   4 active   0 killed     a red supergiant
#9306   3 active   0 killed     a white dwarf
#9307   1 active   0 killed     a horsehead nebula
#9308   1 active   0 killed     poor Andromeda
#9309   1 active   0 killed     the mighty Hercules
#9310   1 active   0 killed     the wild Pegasus
#9311   1 active   0 killed     Orion the hunter
#9312   7 active   0 killed     the Pleiades
#9313   1 active   0 killed     the Head of Draco
#9314   2 active   0 killed     a baby draco
#9315   1 active   0 killed     Aries
#9316   1 active   0 killed     Taurus
#9317   1 active   0 killed     Gemini
#9318   1 active   0 killed     Gemini
#9319   1 active   0 killed     Cancer
#9320   1 active   0 killed     Leo
#9321   1 active   0 killed     Virgo
#9322   1 active   0 killed     Libra
#9323   1 active   0 killed     Scorpio
#9324   1 active   0 killed     Sagittarius
#9325   1 active   0 killed     Capricorn
#9326   1 active   0 killed     Aquarius
#9327   1 active   0 killed     Pisces the mermaid
#9328   1 active   0 killed     Pisces the fish
#9329   1 active   0 killed     Ursa Major the bear
#9330   1 active   0 killed     Cassiopeia the Queen
#9331   1 active   0 killed     Cepheus the King
#9332   1 active   0 killed     Polaris, the polar star
#9401   5 active   0 killed     The mutant beastly fido
#9402   1 active   0 killed     Foreman Floyd
#9403   7 active   0 killed     The Cityguard head
#9404   2 active   0 killed     The revolving drunk
#9405   7 active   0 killed     The toxic slime
#9406   8 active   0 killed     The factory worker
#9407   3 active   0 killed     The factory worker
#9500   1 active   0 killed     the guildmaster
#9501   1 active   0 killed     the guildmaster
#9502   1 active   0 killed     the guildmaster
#9503   1 active   0 killed     the guildmaster
#9504   1 active   0 killed     the receptionist
#9505   1 active   0 killed     the withered mage/bartender
#9506   1 active   0 killed     Brother John
#9507   1 active   0 killed     a panhandler
#9508   1 active   0 killed     a panhandler
#9509   1 active   0 killed     a beggar
#9510   1 active   0 killed     the baker
#9511   1 active   0 killed     the shopkeeper
#9512   1 active   0 killed     Nabil
#9513   1 active   0 killed     Ahkeem the tailor
#9514   1 active   0 killed     Vera the veggie lady
#9515   1 active   0 killed     Butch the meatcutter
#9516   1 active   0 killed     Abdul the armorer
#9517   1 active   0 killed     Igor the weaponsmith
#9518   1 active   0 killed     Cassandra
#9519   1 active   0 killed     the foreman
#9520   2 active   0 killed     a construction worker
#9521   1 active   0 killed     the statue of Nati
#9522   1 active   0 killed     the statue of Alander
#9523   1 active   0 killed     the statue of Zump
#9524   1 active   0 killed     the statue of Nightshade
#9525   1 active   0 killed     the statue of Satin
#9526   1 active   0 killed     the statue of Shandra
#9527   1 active   0 killed     the statue of Furey
#9528   1 active   0 killed     the statue of Landru
#9529   1 active   0 killed     Aziz
#9530   1 active   0 killed     Mustafah
#9531   1 active   0 killed     Fatima
#9532   1 active   0 killed     Kareem
#9533   6 active   0 killed     A nomad merchant
#9534   0 active   0 killed     A bodyguard
#9535   3 active   0 killed     the skinny kid
#9536   7 active   0 killed     the dockworker
#9537   1 active   0 killed     the tax collector
#9538   1 active   0 killed     Gord
#9539   1 active   0 killed     Caramon
#9540   1 active   0 killed     Raistlin
#9541   1 active   0 killed     Curley GreenLeaf
#9542   7 active   0 killed     the wandering prophet
#9543   6 active   0 killed     the alley cat
#9544  13 active   0 killed     the vulture
#9545   2 active   0 killed     the old man
#9546   0 active   0 killed     Conan the Librarian
#9547   1 active   0 killed     the dirt devil
#9548   1 active   0 killed     the lamia
#9549   1 active   0 killed     the raggety dervish
#9550   1 active   0 killed     The Sultan
#9551   8 active   0 killed     a harem girl
#9552   1 active   0 killed     the jailer
#9553   4 active   0 killed     a eunuch
#9554   1 active   0 killed     Nichole, the sultan's favorite
#9555   1 active   0 killed     Allah
#9556   1 active   0 killed     the guildguard
#9557   1 active   0 killed     the guildguard
#9558   1 active   0 killed     the guildguard
#9559   1 active   0 killed     the guildguard
#9560   2 active   0 killed     a servant boy
#9561  12 active   0 killed     the sultan's guard
#9562   8 active   0 killed     the sultans guard
#9563   0 active   0 killed     The chief guard
#9564   1 active   0 killed     the mercenary
#9565   1 active   0 killed     the shipwright
#9566   1 active   0 killed     the blacksmith
#9567   6 active   0 killed     a horse
#9568   2 active   0 killed     a tourist
#9569   1 active   0 killed     Shelbye
#9570   1 active   0 killed     the cryohydra
#9571   1 active   0 killed     the minotaur lizard
#9572   5 active   0 killed     the death dog
#9573   1 active   0 killed     the spotted lion
#9574   1 active   0 killed     the behir
#9575   1 active   0 killed     the chimera
#9576   1 active   0 killed     the couatl
#9577   1 active   0 killed     the giant hornet
#9578   1 active   0 killed     the pegasus
#9579   1 active   0 killed     Elvira
#9580   1 active   0 killed     Braheem
#9581   1 active   0 killed     the high priest
#9582   8 active   0 killed     The Royal Guard
#9583   1 active   0 killed     Patch the bartender
#9584   1 active   0 killed     Stitch, the leather dude.
#9585   1 active   0 killed     the gardener
#9586   1 active   0 killed     the nightmare
#9587   1 active   0 killed     the wolverine
#9588   1 active   0 killed     the mimic
#9589   1 active   0 killed     the mayor
#9590   1 active   0 killed     the chef
#9591   1 active   0 killed     the Ixitxachitl
#9592   9 active   0 killed     the bodyguard
#10401   2 active   0 killed     the Guardian of Hell
#10402   1 active   0 killed     the pile of gold coins
#10403   1 active   0 killed     the male Dee
#10404   1 active   0 killed     the female Dee
#10405   1 active   0 killed     the gold bar
#10406   1 active   0 killed     a scrumptious chicken pot pie
#10407   1 active   0 killed     a yummy beef pot pie
#10408   1 active   0 killed     a yummy vegetable pot pie
#10409   3 active   0 killed     a damned soul
#10410   1 active   0 killed     a tortured soul
#10411   1 active   0 killed     the half-eaten person
#10412   2 active   0 killed     the living wall
#10413   2 active   0 killed     skeletal warrior
#10414   1 active   0 killed     bloody severed arm
#10415   1 active   0 killed     bloody severed foot
#10416   1 active   0 killed     bloody severed nose
#10417   1 active   0 killed     the blood from the fountain
#10418   2 active   0 killed     the lost soul
#10419   1 active   0 killed     the crispy critter
#10420   1 active   0 killed     pile of bones
#10421   2 active   0 killed     the manes
#10422   1 active   0 killed     the prisoner Raiden
#10423   1 active   0 killed     a prisoner in Hell
#10424   1 active   0 killed     a prisoner in Hell
#10425   3 active   0 killed     demonguard
#10426   2 active   0 killed     the burning fool
#10427   3 active   0 killed     male construction worker
#10428   3 active   0 killed     the female construction worker
#10430   1 active   0 killed     the fire devil
#10431   1 active   0 killed     the wall of fire
#10432   1 active   0 killed     the hell hound
#10433   1 active   0 killed     the frozen body
#10434   1 active   0 killed     the ice devil
#10435   1 active   0 killed     the trapped soul
#10436   2 active   0 killed     the half frozen body
#10437   4 active   0 killed     the killer penguin
#10438   2 active   0 killed     the I-scream worker
#10439   1 active   0 killed     the Ice Screamer
#10440   1 active   0 killed     the Demonic Foreman
#10441   1 active   0 killed     Secretary of Hell
#10442   2 active   0 killed     office worker from Hell
#10443   3 active   0 killed     records worker
#10444   1 active   0 killed     Santa Claus
#10445   1 active   0 killed     High Priest of Hell
#10446   1 active   0 killed     a bowl of blood
#10447   1 active   0 killed     jury member
#10448   1 active   0 killed     Judge Whopper
#10449   1 active   0 killed     Lawyer from Hell
#10450   1 active   0 killed     Complaints Officer
#10451   1 active   0 killed     bastard hiramoto
#10452   3 active   0 killed     maintenance worker
#10453   2 active   0 killed     weeds
#10454   1 active   0 killed     Stanley
#10455   1 active   0 killed     horse carcass
#10456   1 active   0 killed     stomach dragon
#10457   1 active   0 killed     rancid turkey leg
#10458   1 active   0 killed     reactor specialist
#10459   1 active   0 killed     reactor worker
#10460   1 active   0 killed     Homer Simpson
#10461   1 active   0 killed     devil's food cake
#10462   1 active   0 killed     mad cook
#10463   2 active   0 killed     frantic lady
#10464   1 active   0 killed     nuclear technician
#10465   1 active   0 killed     stray proton
#10466   2 active   0 killed     radiation
#10467   1 active   0 killed     the Chief Engineer of Hell
#10468   1 active   0 killed     the Greater Fire Demon
#10469   2 active   0 killed     side of frozen beef
#10470   1 active   0 killed     guard dog
#10471   1 active   0 killed     juicy steak

```

</details>

#### obj.dmp

Same on both (1269 lines).

<details><summary>output</summary>

```text

Object Analysis
---------------
#1      0 active   0 reset      a silver coin
#2      0 active   0 reset      a gold coin
#3      0 active   0 reset      %d gold coins
#4      0 active   0 reset      %d silver coins
#5      0 active   0 reset      %d silver coins and %d gold coins
#10     0 active   0 reset      the corpse of %s
#11     0 active   0 reset      the corpse of %s
#12     0 active   0 reset      the head of %s
#13     0 active   0 reset      the heart of %s
#14     0 active   0 reset      the arm of %s
#15     0 active   0 reset      the leg of %s
#16     0 active   0 reset      the guts of %s
#17     0 active   0 reset      the brains of %s
#20     0 active   0 reset      a Magic Mushroom
#21     0 active   0 reset      a bright ball of light
#22     0 active   0 reset      a magical spring
#23     0 active   0 reset      a floating disc
#25     0 active   0 reset      a shimmering gate
#100    3 active   3 reset      a bunch of smurfberries
#101    1 active   1 reset      a pair of glasses
#102    4 active   4 reset      a smurf hat
#103    2 active   2 reset      a small axe
#104    1 active   1 reset      a small necklace
#105    1 active   1 reset      a pink potion
#106    1 active   1 reset      a small wand
#107    1 active   1 reset      a tiny key
#108    1 active   1 reset      a smurf well
#109    1 active   1 reset      a small key
#300    1 active   1 reset      a small dusk of timian herbs
#301    1 active   1 reset      a small dusk of black gyvel
#302    1 active   1 reset      a small dusk of poison ivy
#303    1 active   1 reset      a dark red jar
#304    4 active   4 reset      wild flowers
#307    1 active   1 reset      a strange amulet
#308    1 active   1 reset      a druish staff
#309    1 active   1 reset      a rabbit roast
#310    1 active   1 reset      a strange template
#311    1 active   1 reset      a clear potion
#312    1 active   1 reset      a scroll titled 'jhyfrdow'
#600    1 active   1 reset      a hand axe
#601    4 active   4 reset      a meat cleaver
#602    2 active   2 reset      a side of beef
#603    2 active   2 reset      a side of pork
#604    2 active   2 reset      a side of horse
#605    2 active   2 reset      a defeathered chicken
#606    1 active   1 reset      an emerald ring
#607    1 active   1 reset      a glass trinket
#608    1 active   1 reset      a golden necklace
#609    2 active   2 reset      a head of cabbage
#610    2 active   2 reset      a head of lettuce
#611    3 active   3 reset      a bottle of milk
#612    2 active   2 reset      an apple
#613    2 active   2 reset      an ear of corn
#614    1 active   1 reset      a pile of hay
#615    3 active   3 reset      a pitchfork
#616    7 active  14 reset      a leather vest
#617    1 active   1 reset      some leather sleeves
#618    1 active   1 reset      some leather leggings
#619    1 active   1 reset      some leather boots
#620    8 active  27 reset      an Ofcol signet ring
#621    8 active  15 reset      brass plate
#622    2 active   2 reset      a brass helm
#623    3 active   3 reset      brass leggings
#624    2 active   2 reset      brass boots
#625    2 active   2 reset      brass gauntlets
#626    2 active   2 reset      brass sleeves
#627    6 active   8 reset      a brass shield
#628    2 active   2 reset      a brass girth
#629    1 active   1 reset      a brass bracer
#630    7 active  14 reset      a claymore
#631    2 active   2 reset      silver plate
#632    2 active   2 reset      a silver helm
#633    1 active   1 reset      silver leggings
#634    1 active   1 reset      silver boots
#635    1 active   1 reset      silver gauntlets
#636    1 active   1 reset      silver sleeves
#637    1 active   1 reset      the silver shield
#638    1 active   1 reset      the silver girth
#639    1 active   1 reset      platinum plate
#640    1 active   1 reset      the platinum helmet
#641    1 active   1 reset      platinum leggings
#642    1 active   1 reset      platinum boots
#643    1 active   1 reset      platinum gauntlets
#644    1 active   1 reset      platinum sleeves
#645    1 active   1 reset      the platinum spiked shield
#646    1 active   1 reset      the platinum girth
#647    1 active   1 reset      holy Avenger
#648    4 active   4 reset      a shot of whiskey
#649    5 active   5 reset      a quart of ale
#650    4 active   4 reset      a quart of port brew
#651    6 active   6 reset      the citadel key
#652    1 active   1 reset      the Holy Symbol of Bahamut
#653    2 active   2 reset      a ranseur
#654    6 active   6 reset      a golden dragonscale torso
#655    0 active   0 reset      a golden dragonhelm
#656    1 active   1 reset      golden dragonscale leggings
#657    2 active   2 reset      golden dragonscale boots
#658    1 active   1 reset      golden dragonscale gauntlets
#659    1 active   1 reset      golden dragonscale sleeves
#660    6 active   6 reset      a golden dragonscale shield
#661    1 active   1 reset      a golden dragonscale girth
#662    3 active   3 reset      the golden claw
#663    1 active   1 reset      the Gold Dragon Orb
#664    4 active   4 reset      a golden robe
#665    3 active   3 reset      a house key
#666    3 active   3 reset      a broom
#667    1 active   1 reset      a chest
#668    1 active   1 reset      the Golden Claw
#669    3 active   3 reset      the golden claw
#900    1 active   1 reset      the Aegis
#901    1 active   1 reset      the Thunder Bolt
#902    1 active   1 reset      a Winged Helmet
#903    1 active   1 reset      the spear of Ares
#904    2 active   2 reset      a pair of winged sandals
#905    2 active   2 reset      an ivory staff
#906    1 active   1 reset      poseidon's Trident
#907    2 active   2 reset      a silver bow
#908    2 active   2 reset      flaming gauntlets
#909    6 active   9 reset      ambrosia
#910    2 active   2 reset      a glowing necklace
#911    2 active   2 reset      a sapphire ring
#912    1 active   1 reset      a brightly glowing shield
#913    3 active   3 reset      a notched axe
#914    3 active   3 reset      a bunch of grapes
#915    2 active   2 reset      a fan made of peacock feathers
#916    2 active   2 reset      a lute
#917    2 active   2 reset      a gold nugget
#918    1 active   1 reset      an apple
#919    3 active   3 reset      a pear
#920    1 active   1 reset      a orange
#921    3 active   3 reset      a kiwi
#922    1 active   1 reset      the Amulet of Ra
#923    1 active   1 reset      the Sword of the Sun
#924    1 active   1 reset      a blue robe
#925    1 active   1 reset      a wide brimmed hat
#926    7 active   9 reset      nectar
#927    1 active   1 reset      a Cell key
#928    1 active   1 reset      a secret map of Olympus
#1001   0 active   0 reset      a red rose
#1100   1 active   1 reset      the rainbow staff
#1101   1 active   1 reset      sting
#1102   1 active   1 reset      a sign
#1103   4 active   4 reset      a pipeweed bread
#1104   1 active   1 reset      a silvery cloak
#1105   1 active   1 reset      the One Ring
#1106   1 active   1 reset      an elven spear
#1107   1 active   1 reset      a mithril axe
#1108   1 active   1 reset      the thain girth
#1109   0 active   0 reset      a tiny dagger
#1110   7 active   8 reset      an egg
#1111   1 active   1 reset      a bag
#1112   1 active   1 reset      a lantern
#1113   1 active   1 reset      a bardiche
#1114   0 active   0 reset      a flail
#1115   3 active   3 reset      a wooden bardiche
#1116   3 active   4 reset      a shiriff's dagger
#1117   1 active   1 reset      the Thain's club
#1301   1 active   1 reset      an oven
#1302   1 active   1 reset      a meat locker
#1304   1 active   1 reset      a slice of pizza
#1305   1 active   1 reset      a large chunk of meat
#1306   1 active   1 reset      a finger sandwich
#1307   1 active   2 reset      a straw broom
#1308   0 active   0 reset      a coffee machine
#1309   0 active   0 reset      a cabinet
#1310   1 active   1 reset      a bar of silver
#1311   1 active   1 reset      a bar of gold
#1312   1 active   1 reset      a bar of mithril
#1313   1 active   1 reset      a bar of adamantite
#1314   1 active   1 reset      a mithril hammer
#1315   1 active   1 reset      a chest
#1316   1 active   1 reset      a small key
#1317   1 active   1 reset      a long sword
#1318   1 active   1 reset      a silver dagger
#1319   1 active   1 reset      a curved scimitar
#1320   1 active   1 reset      a wooden staff
#1321   1 active   1 reset      a silver chased cabinet
#1322   1 active   1 reset      a silver chased cabinet
#1323   1 active   1 reset      an old key
#1324   0 active   0 reset      a silvery key
#1325   1 active   1 reset      a silvery key
#1326   1 active   1 reset      a red and white staff
#1327   1 active   1 reset      a burnt staff
#1328   1 active   1 reset      a black rod
#1329   1 active   1 reset      a wooden stick
#1330   1 active   1 reset      a metal wand
#1331   1 active   1 reset      a black cauldron
#1332   1 active   1 reset      a small pair of bat wings
#1333   1 active   1 reset      an eyeball
#1334   1 active   1 reset      the book of magic
#1335   1 active   1 reset      a pair of spectacles
#1336   1 active   1 reset      a golden altar
#1337   1 active   1 reset      a heart shaped medallion
#1338   1 active   1 reset      a large chest
#1339   1 active   1 reset      an intricately carved key
#1340   1 active   1 reset      a pile of coins
#1341   1 active   1 reset      a brown cloak
#1342   1 active   1 reset      a chameleon poncho
#1343   1 active   1 reset      a pair of old boots
#1344   1 active   1 reset      a seashell ring
#1345   1 active   1 reset      a leather backpack
#1351   1 active   1 reset      a herbal brew
#1352   1 active   1 reset      a waybread
#1355   1 active   1 reset      a meat cleaver
#1356   1 active   1 reset      some chain shackles
#1357   1 active   1 reset      a silvery dagger
#1359   1 active   1 reset      a scroll
#1360   1 active   1 reset      a bound scroll
#1361   1 active   1 reset      a long cylindrical tube
#1362   1 active   1 reset      an old scroll
#1363   1 active   1 reset      a scroll written on blue paper
#1364   1 active   1 reset      a leather pouch
#1365   1 active   1 reset      a silver stirring spoon
#1366   0 active   0 reset      a blue potion
#1367   1 active   1 reset      a bright red potion
#1368   1 active   1 reset      a green potion
#1369   1 active   1 reset      an effervescent potion
#1370   1 active   1 reset      a milky white potion
#1371   1 active   1 reset      a black staff
#1372   1 active   1 reset      a golden flute
#1373   1 active   1 reset      a small figurine
#1374   1 active   1 reset      a holstered belt
#1375   1 active   1 reset      a blackened wand
#1376   1 active   1 reset      a runed chisel
#1377   1 active   1 reset      a beltpouch
#1378   1 active   1 reset      some sparkling dust
#1379   1 active   1 reset      a dark cowl
#1380   1 active   1 reset      an ashen wand
#1381   1 active   1 reset      a huge spiked club
#1382   1 active   1 reset      a grey robe
#1383   1 active   1 reset      a long grey cloak
#1384   1 active   1 reset      a glinting silver bracelet
#1385   1 active   1 reset      an iron shod staff
#1386   1 active   3 reset      a ward minor
#1387   1 active   1 reset      a black robe
#1388   1 active   1 reset      an onyx bracelet
#1389   1 active   1 reset      a dark black cloak
#1390   1 active   1 reset      a sharp shard of obsidian
#1391   1 active   1 reset      a white robe
#1392   1 active   1 reset      a white gold bracelet
#1393   1 active   1 reset      a white cloak
#1394   1 active   1 reset      an ivory hilted dagger
#1395   1 active   1 reset      a spiked collar
#1396   0 active   0 reset      a shimmering cloak of many colors
#1397   1 active   1 reset      a small emerald ring
#1398   1 active   1 reset      an emerald bracelet
#1399   1 active   1 reset      a ward major
#1400   1 active   1 reset      the ebony kris
#1401   1 active   1 reset      a tight fitting green dragon scale shirt
#1402   1 active   1 reset      a fridge
#1403   1 active   1 reset      a bottle of Absolut vodka
#1404   1 active   1 reset      a bottle of cranberry juice
#1500   1 active   1 reset      a bloody key
#1501   1 active   1 reset      a dirty key
#1502   3 active   3 reset      a toy boomerang
#1503   4 active   4 reset      a gnarled staff
#1504   4 active   4 reset      a gnome sword
#1505   2 active   2 reset      a studded shield
#1506   1 active   1 reset      a bloody potion
#1507   1 active   1 reset      a bloody cloak
#1508   1 active   1 reset      a bat ring
#1509   1 active   1 reset      a bead necklace
#1510   1 active   1 reset      an electrum sword
#1511   2 active   2 reset      a wicker basket
#1512   2 active   2 reset      some peanuts
#1513   1 active   1 reset      some grain
#1514   1 active   1 reset      a skiff
#1515   0 active   0 reset      a pair of gnome boots
#1516   2 active   2 reset      a pile of coins
#1517   2 active   2 reset      a pile of coins
#1519   0 active   0 reset      a stone shield
#1520   1 active   1 reset      heavy banded mail
#1521   6 active   6 reset      a large club
#1522   0 active   0 reset      a banana
#1523   0 active   0 reset      a potion of life healing
#1524   8 active   8 reset      a wooden club
#1601   1 active   1 reset      a rusty cleaver
#1602   1 active   1 reset      the fine mace
#1603   1 active   1 reset      a long elven dagger
#1604   5 active   5 reset      a steel broad sword
#1605   1 active   1 reset      a steel broad sword
#1606   1 active   1 reset      the rod of might
#1612   1 active   1 reset      a black kite shield
#1614   1 active   1 reset      a commander's helm
#1615   1 active   1 reset      a mithril bracer
#1616   1 active   1 reset      a dark blue cloak
#1621   3 active   3 reset      a dark red potion
#1651   1 active   1 reset      a bronze chest
#1652   1 active   1 reset      a barrel of ale
#1691   0 active   0 reset      the twin towers key
#1692   1 active   1 reset      a strange key
#1701   3 active   3 reset      a short bow
#1702   1 active   1 reset      a long bow
#1704   0 active   0 reset      an ancient long sword
#1711   2 active   2 reset      a fur cap
#1712   0 active   0 reset      a pair of travelling boots
#1713   1 active   1 reset      a bronze ring
#2001   1 active   1 reset      a glowing key
#2002   1 active   1 reset      a suit of granite platemail
#2003   1 active   1 reset      an onyx ring
#2004   1 active   1 reset      the neutralizer
#2005   1 active   1 reset      the sword Excalibur
#2006   1 active   1 reset      a kingly crown
#2007   1 active   1 reset      stone
#2008   1 active   1 reset      a flask of holy water
#2009  13 active  14 reset      a suit of chainmail
#2010   1 active   1 reset      a white cape
#2011   1 active   1 reset      the shield of defense
#2012   1 active   1 reset      a dragonscale shield
#2013   1 active   1 reset      a prism wand
#2014   1 active   1 reset      a shadow cloak
#2015   9 active   9 reset      a misty potion
#2016  10 active  11 reset      a templar's sword
#2101  25 active  25 reset      a Troll gang jacket
#2102  24 active  24 reset      an Ogre gang jacket
#2103   4 active   4 reset      a hefty length of chain
#2104   4 active   4 reset      a metal shield
#2105   4 active   4 reset      a spray paint can
#2106   1 active   1 reset      a stiletto
#2107   3 active   3 reset      spiked heeled boots
#2108   4 active   4 reset      a mirror
#2109   3 active   3 reset      comfortable leather gloves
#2110  10 active  10 reset      a patrol club
#2111   3 active   3 reset      a troll signet ring
#2112   2 active   2 reset      brass knuckles
#2113   3 active   3 reset      a lead pipe
#2114   9 active   9 reset      a studded Troll gang jacket
#2115   9 active   9 reset      a studded Ogre gang jacket
#2116   5 active   5 reset      a police whistle
#2117   3 active   3 reset      a pair of black leather pants
#2118   4 active   4 reset      a switchblade
#2119   1 active   1 reset      a broken bottle
#2200   5 active   5 reset      a jagged spear
#2201   1 active   1 reset      a silver dagger
#2202   1 active   1 reset      a dragon's tooth knife
#2203   1 active   1 reset      a dragon skin bracelet
#2204   1 active   1 reset      a black silk belt
#2210   1 active   1 reset      a white silk belt
#2211   1 active   1 reset      a platinum bracelet.
#2220   1 active   1 reset      a holy symbol
#2221   0 active   0 reset      a plain black robe
#2222   1 active   1 reset      an emerald sword
#2223   2 active   2 reset      a stone club
#2224   0 active   0 reset      a diamond ring
#2230   0 active   0 reset      a copper ring
#2231   1 active   1 reset      a steel key
#2232   1 active   1 reset      a ruby key
#2233   1 active   1 reset      a white key
#2234   1 active   1 reset      a grey key
#2237   0 active   0 reset      a stone key
#2240   1 active   1 reset      a black key
#2241   1 active   1 reset      a platinum key
#2242   1 active   1 reset      a crested shield
#2243   1 active   1 reset      a golden wand
#2244   1 active   1 reset      a silver staff
#2245   1 active   1 reset      the staff of the dragon
#2246   1 active   1 reset      scale mail
#2250   1 active   1 reset      a black staff
#2251   1 active   1 reset      a cyan potion
#2252   1 active   1 reset      a magenta potion
#2254   1 active   1 reset      a pair of spiked gauntlets
#2260   1 active   1 reset      a golden scimitar
#2261   2 active   2 reset      a diamond brooch
#2270   1 active   1 reset      a runed scroll
#2271   1 active   1 reset      a pair of dragon skin gloves
#2275   1 active   1 reset      a helm of dragon kind
#2276   1 active   1 reset      a fur cloak
#2280   1 active   1 reset      a pair of dragon scale leggings
#2281   1 active   1 reset      a set of dragon scale sleeves
#2285   1 active   1 reset      a dragon tailed whip
#2286   2 active   2 reset      a copper hammer
#2287   4 active   4 reset      a silver dagger
#2299   1 active   1 reset      a tarnished gold key
#2300   1 active   1 reset      a pair of minotaur combat gloves
#2301   1 active   1 reset      a suit of spiked garde armor
#2302   1 active   1 reset      a pair of black minotaur greaves
#2303   1 active   1 reset      a pair of black minotaur vambraces
#2304   1 active   1 reset      the rod of weaponry
#2305   1 active   1 reset      a pitch black cloak
#2306   1 active   1 reset      a black plate neckguard
#2307   1 active   1 reset      a pair of spiked gauntlets
#2308   1 active   1 reset      the shadow shield
#2309   1 active   1 reset      a shortsword named "Nightbringer"
#2310   1 active   1 reset      a golden helm and visor
#2311   1 active   1 reset      a gilded gold breast plate
#2312   1 active   1 reset      a billowing white cape
#2313   1 active   1 reset      a huge tower shield
#2314   1 active   1 reset      a huge mace named "Dawnbringer"
#2315   1 active   1 reset      a pair of wire rimmed spectacles
#2316   1 active   1 reset      a banded ring
#2317   1 active   1 reset      a minor globe of invulnerability
#2318   1 active   1 reset      a gnarled magius staff
#2319   1 active   1 reset      a girdle of many pouches
#2320   1 active   1 reset      a heavy woolen robe
#2321   1 active   1 reset      a brooch of life
#2322   1 active   1 reset      a manual of healing arts
#2323   1 active   1 reset      a huge mithril mace
#2324   1 active   1 reset      a golden holy symbol
#2325   1 active   1 reset      a thick marble ring
#2326   1 active   1 reset      a thick marble bracelet
#2327   1 active   1 reset      boots of striding
#2328   1 active   1 reset      an icy white cloak
#2329   1 active   1 reset      an ice staff
#2330   1 active   1 reset      a carved wooden ring
#2331   1 active   1 reset      the horn of life
#2332   1 active   1 reset      the belt of life
#2333   1 active   1 reset      a blood red stone
#2334   1 active   1 reset      a huge crossbow
#2335   1 active   1 reset      a small leather pack
#2336   1 active   1 reset      a black leather hood
#2337   1 active   1 reset      a pair of black leather sleeves
#2338   1 active   1 reset      a pair of black leather pants
#2339   1 active   1 reset      a wicked shortsword
#2340   1 active   1 reset      a major globe of invulnerability
#2341   1 active   1 reset      a suit of black minotaur chainmail
#2342   1 active   1 reset      a spiked buckler
#2343   1 active   1 reset      a studded ring
#2344   1 active   1 reset      a horned minotaur helm
#2345   1 active   1 reset      mahn-Tor's Great Axe
#2346   1 active   1 reset      a suit of ethereal plate
#2347   1 active   1 reset      an ethereal helm
#2348   1 active   1 reset      an ethereal blade
#2349   1 active   1 reset      a willow branch
#2350   1 active   1 reset      the keep key
#2351   1 active   1 reset      a red key
#2352   1 active   1 reset      a black key
#2353   1 active   1 reset      a white key
#2354   1 active   1 reset      a brown key
#2355   1 active   1 reset      a yellow key
#2356   1 active   1 reset      a maroon key
#2357   1 active   1 reset      a green key
#2358   1 active   1 reset      a grey key
#2359   1 active   1 reset      a runed key
#2360   3 active   3 reset      a pair of fur lined boots
#2361   3 active   3 reset      the white pelt of a yeti
#2362   5 active   5 reset      a kopesh sword
#2363   3 active   3 reset      a pair of steel vambraces
#2364   3 active   3 reset      a pair of steel greaves
#2365   3 active   3 reset      a battle axe
#2366   9 active   9 reset      a steel breast plate
#2367   3 active   3 reset      a steel helm
#2368   3 active   3 reset      a huge halberd
#2369   2 active   2 reset      a blue steel helm and visor
#2370   2 active   2 reset      a pair of blue steel greaves
#2371   2 active   2 reset      a pair of blue steel vambraces
#2372   2 active   2 reset      a two-handed sword
#2373   2 active   2 reset      a red steel helm and visor
#2374   2 active   2 reset      a pair of red steel greaves
#2375   2 active   2 reset      a pair of red steel vambraces
#2376   2 active   2 reset      a minotaur glaive
#2377   2 active   2 reset      a crimson steel helm and visor
#2378   2 active   2 reset      a pair of crimson steel greaves
#2379   2 active   2 reset      a pair of crimson steel vambraces
#2380   2 active   2 reset      a huge morningstar
#2381   1 active   1 reset      some huge spiked brass knuckles
#2382   1 active   1 reset      a multi-colored key ring
#2383   1 active   1 reset      a huge wooden maul
#2384   1 active   1 reset      a misty potion
#2385   2 active   2 reset      a belt pouch
#2386   4 active   4 reset      an ogre spear
#2387   4 active   4 reset      an ogre war club
#2388   1 active   1 reset      a bearskin cloak
#2389   1 active   1 reset      a pair of feathered earrings
#2390   1 active   1 reset      gauntlets of ogre power
#2391   1 active   1 reset      a massive club
#2392   3 active   3 reset      a thick fur cape
#2393   3 active   3 reset      a fur lined tunic
#2800   1 active   1 reset      the cadaver-toy
#2801   1 active   1 reset      the heap of carnage
#2802   1 active   1 reset      the troll skin
#2803   1 active   1 reset      an opal ring
#2804   1 active   1 reset      a leather belt
#2805   1 active   1 reset      a cracked bone
#3000   3 active   3 reset      a barrel of beer
#3001   2 active   2 reset      a bottle of beer
#3002   3 active   3 reset      a bottle of ale
#3003   5 active   5 reset      a bottle of firebreather
#3004   4 active   4 reset      a bottle of local specialty
#3005   1 active   1 reset      Hassan's scimitar
#3006   0 active   0 reset      A Clan Stone
#3009   2 active   2 reset      a big pot pie
#3010   3 active   1 reset      the donation pit
#3011   1 active   1 reset      a bread
#3012   1 active   1 reset      a cinnamon roll
#3013   1 active   1 reset      a batch of Sara's cookies
#3014   1 active   1 reset      a blueberry danish
#3020   2 active   2 reset      a dagger
#3021   7 active   7 reset      a small sword
#3022  26 active  26 reset      a long sword
#3023   4 active   6 reset      a club
#3024   1 active   1 reset      a mace
#3025   2 active   3 reset      a hand axe
#3026   3 active   3 reset      a battle axe
#3027   2 active   2 reset      a spear
#3028   2 active   2 reset      a wooden staff
#3029   2 active   2 reset      a flail
#3030   2 active   2 reset      a torch
#3031   3 active   3 reset      a hooded brass lantern
#3032   2 active   1 reset      a bag
#3033   1 active   1 reset      a box
#3039   1 active   1 reset      a scroll of cancellation
#3040   1 active   1 reset      a scroll of identify
#3041   1 active   1 reset      a yellow potion of see invisible
#3042   1 active   1 reset      a scroll of recall
#3043   1 active   1 reset      a ring of protection
#3044   1 active   1 reset      a wand of magic missiles
#3045   2 active   2 reset      a scale mail jacket
#3046   0 active   0 reset      a bronze breast plate
#3047   0 active   0 reset      a special bronze breast plate
#3050   1 active   1 reset      a raft
#3051   1 active   1 reset      a canoe
#3052   2 active   2 reset      a leather bracer
#3053   1 active   1 reset      a leather belt
#3054   1 active   1 reset      a leather girdle
#3060   2 active   2 reset      a leather jerkin
#3061   2 active   2 reset      a leather cap
#3062   1 active   1 reset      a pair of leather pants
#3063   1 active   1 reset      a pair of leather boots
#3064   1 active   1 reset      a pair of leather gloves
#3065   1 active   1 reset      a pair of leather sleeves
#3066   3 active   3 reset      a hard leather jerkin
#3067   1 active   1 reset      a hard leather cap
#3068   2 active   2 reset      a pair of hard leather pants
#3069   2 active   2 reset      a pair of hard leather boots
#3070   1 active   1 reset      a pair of hard leather gloves
#3071   1 active   1 reset      a pair of hard leather sleeves
#3072   7 active   7 reset      a scale mail jerkin
#3073   1 active   1 reset      a scale mail coif
#3074   3 active   3 reset      a long scale mail skirt
#3075   2 active   2 reset      a pair of reinforced boots
#3076   2 active   2 reset      a pair of reinforced gloves
#3077   3 active   3 reset      a pair of scale mail sleeves
#3080   1 active   1 reset      a potion of healing
#3081   1 active   1 reset      a potion of sanctuary
#3082   1 active   1 reset      a potion of divine protection
#3083   1 active   1 reset      a potion of cure light wounds
#3084   1 active   1 reset      a potion of cure serious wounds
#3085   1 active   1 reset      a potion of cure critical wounds
#3086   1 active   1 reset      a bottle of antidote
#3087   1 active   1 reset      a potion of cure blindness
#3088   1 active   1 reset      a vial of holy water
#3089   1 active   1 reset      a potion of armor
#3090   1 active   1 reset      a potion of negation
#3091   1 active   1 reset      a potion of flying
#3092   1 active   1 reset      a potion of true sight
#3097   2 active   2 reset      a small metal shield
#3100   2 active   2 reset      a cup of tea
#3101   1 active   1 reset      a cup of coffee
#3102   1 active   1 reset      a cup of water
#3105   2 active   2 reset      a bronze bracer
#3106   0 active   0 reset      an iron bracer
#3110   2 active   2 reset      a chain mail shirt
#3111   1 active   1 reset      a chain mail coif
#3112   1 active   1 reset      a long chain mail skirt
#3113   1 active   1 reset      a pair of iron-bound boots
#3114   2 active   2 reset      a pair of chain mail gauntlets
#3115   1 active   1 reset      a pair of chain mail sleeves
#3116   2 active   2 reset      a large metal shield
#3117   2 active   3 reset      a small wooden shield
#3120   1 active   1 reset      a key
#3121   1 active   1 reset      a key
#3122   1 active   1 reset      a key
#3123   1 active   1 reset      a key
#3124   1 active   1 reset      a long sword
#3129   0 active   0 reset      a pair of hand cuffs
#3130   1 active   1 reset      the desk
#3131   1 active   1 reset      the safe
#3132   1 active   1 reset      the silver coins
#3133   0 active   0 reset      the City Key
#3134   3 active   3 reset      the Bench
#3135   3 active   3 reset      a fountain
#3136   1 active   1 reset      a small pile of coins
#3137   1 active   1 reset      a steel key
#3138   2 active   2 reset      a buffalo water skin
#3139   1 active   1 reset      the receptionist's letter of resignation
#3140   1 active   1 reset      the bank's notice of liquidation
#3150   1 active   1 reset      a cup of cinnamon coffee
#3151   1 active   1 reset      a bowl of chicken noodle soup
#3152   1 active   1 reset      a bowl of beef stew
#3153   1 active   1 reset      a biscuit
#3154   1 active   1 reset      a bottle of George Killian's Irish Red
#3161   0 active   0 reset      a white key
#3162   5 active   1 reset      a map of the city of Midgaard
#3163   1 active   1 reset      a map of Thera
#3164   1 active   1 reset      a map of southern Midgaard
#3165   1 active   1 reset      a map of the Dwarven Kingdom
#3166   1 active   1 reset      a map of the first level of Moria
#3167   1 active   1 reset      a map of New Thalos
#3168   1 active   1 reset      a map of Olympus
#3200  15 active  15 reset      the juke
#3237   0 active   0 reset      the donation pit
#3238   0 active   0 reset      a buffalo water skin
#3240   0 active   0 reset      a scroll of identify
#3241   0 active   0 reset      a yellow potion of see invisible
#3242   0 active   0 reset      a scroll of recall
#3280   0 active   0 reset      a potion of healing
#3281   0 active   0 reset      a potion of sanctuary
#3282   0 active   0 reset      a potion of divine protection
#3283   0 active   0 reset      a potion of cure light wounds
#3284   0 active   0 reset      a potion of cure serious wounds
#3285   0 active   0 reset      a potion of cure critical wounds
#3286   0 active   0 reset      a bottle of antidote
#3287   0 active   0 reset      a potion of cure blindness
#3288   0 active   0 reset      a vial of holy water
#3289   0 active   0 reset      a potion of armor
#3290   0 active   0 reset      a potion of negation
#3291   0 active   0 reset      a potion of flying
#3292   0 active   0 reset      a potion of true sight
#3349   2 active   2 reset      a glowing long sword
#3350  29 active  29 reset      a standard issue sword
#3351  14 active  14 reset      a standard issue dagger
#3352   0 active   0 reset      a standard issue mace
#3353  18 active  20 reset      a standard issue vest
#3354   3 active   3 reset      a standard issue shield
#3355   2 active   2 reset      a standard issue cloak
#3356   1 active   1 reset      a standard issue helmet
#3357   1 active   1 reset      a pair of standard issue leggings
#3358   1 active   1 reset      a pair of standard issue boots
#3359   1 active   1 reset      a pair of standard issue gloves
#3360   1 active   1 reset      a pair of standard issue sleeves
#3361   2 active   2 reset      a standard issue cape
#3362   2 active   2 reset      a standard issue belt
#3363   2 active   2 reset      a standard issue bracer
#3364  24 active  24 reset      a city guard signet ring
#3365  23 active  24 reset      a war banner
#3371   0 active   0 reset      a diamond wedding ring
#3372   0 active   0 reset      a gold wedding band
#3373   1 active   1 reset      a small pearl
#3374   1 active   1 reset      a garnet
#3375   1 active   1 reset      an emerald
#3376   1 active   1 reset      a ruby
#3377   1 active   1 reset      a diamond
#3378   1 active   1 reset      an opal
#3400   1 active   1 reset      a candlestick
#3402   4 active   5 reset      a nightgaunt's tickler
#3403   3 active   3 reset      disgusting pinkish plasma webbing
#3410   1 active   1 reset      a queerly shaped rod
#3411   1 active   1 reset      a large black dirty key
#3412   1 active   1 reset      the mummified head of Jubal the Benevolent
#3413   1 active   1 reset      a black marble ring
#3414   2 active   2 reset      a whisper thin rapier
#3415   1 active   1 reset      a stone sarcophagus
#3416   1 active   1 reset      a heavy iron key
#3417   1 active   1 reset      a wineflask
#3418   1 active   1 reset      a mound of coins fit for a dead king
#3419   1 active   1 reset      key to the coffin
#3420   1 active   1 reset      a hidden compartment in the room
#3421   4 active   4 reset      a rusty curved scimitar
#3422   5 active   5 reset      a piece of slime
#3423   1 active   1 reset      an artist's smock
#3424   1 active   1 reset      a tightly rolled scroll
#3425   2 active   2 reset      an auburn-colored orb
#3426   1 active   1 reset      a bar of gold
#3427   1 active   1 reset      a dark black cape
#3428   1 active   1 reset      the pitch-black flaming longsword
#3429   1 active   1 reset      a worn and dented breast plate
#3430   1 active   1 reset      a silver key
#3500   8 active   8 reset      a goblin's short sword
#3501   1 active   1 reset      a long spear
#3502   4 active   4 reset      a black horned helmet
#3503   1 active   1 reset      a stained travelling cloak
#3504   1 active   1 reset      an enchanted leather bracer
#3505   1 active   1 reset      a rune-covered knife
#3600   0 active   0 reset      a candlestick
#3601   1 active   1 reset      a brandy bottle
#3602   1 active   1 reset      a brandy bottle
#3603   2 active   2 reset      a wheelbarrow
#3604   1 active   1 reset      a shovel
#3605   1 active   1 reset      a rake
#3610   5 active   5 reset      a dusty skeleton
#3611   1 active   1 reset      a amethyst
#3612   1 active   1 reset      a silver pendant
#3613   1 active   1 reset      a silver dagger
#3700   0 active   0 reset      a sub issue mace
#3701   0 active   0 reset      a sub issue dagger
#3702   5 active   0 reset      a sub issue sword
#3703   5 active   0 reset      a sub issue vest
#3704   5 active   0 reset      a sub issue shield
#3705   2 active   2 reset      a sub issue cloak
#3706   1 active   1 reset      a sub issue helmet
#3707   1 active   1 reset      a pair of sub issue leggings
#3708   1 active   1 reset      a pair of sub issue boots
#3709   1 active   1 reset      a pair of sub issue gloves
#3710   1 active   1 reset      a pair of sub issue sleeves
#3711   1 active   1 reset      a sub issue cape
#3712   1 active   1 reset      a sub issue belt
#3713   2 active   2 reset      a sub issue bracer
#3714   1 active   1 reset      a key
#3715   1 active   1 reset      a mud school diploma
#3716   5 active   0 reset      a war banner
#3717   0 active   0 reset      a sub issue spear
#3718   0 active   0 reset      a sub issue staff
#3719   0 active   0 reset      a sub issue axe
#3720   0 active   0 reset      a sub issue flail
#3721   0 active   0 reset      a sub issue whip
#3722   0 active   0 reset      a sub issue glaive
#4000   1 active   1 reset      a yellow and green ring
#4001   1 active   1 reset      a corpse
#4002   1 active   1 reset      some coins
#4003   1 active   1 reset      a rusty dagger
#4004   2 active   2 reset      a bullwhip
#4005   1 active   1 reset      a huge club
#4006   1 active   1 reset      some smelly furs
#4050   2 active   2 reset      a purple potion
#4051   1 active   1 reset      a metal helmet
#4052   4 active   4 reset      a mushroom
#4053   1 active   1 reset      a thieves dirk
#4054   1 active   1 reset      a war axe
#4055   2 active   2 reset      a broad sword
#4056   1 active   1 reset      a two-headed flail
#4057   2 active   2 reset      a heavy iron mace
#4058   1 active   1 reset      a falchion
#4059   1 active   1 reset      a voulge
#4100   1 active   1 reset      the black demon blade
#4101   1 active   1 reset      swordsman's gloves
#4102   1 active   1 reset      a scroll which reads "ysafg"
#4103   2 active   2 reset      a green slime mold
#4104   3 active   3 reset      a green slime mold
#4105   2 active   2 reset      an iron-shod staff
#4150   1 active   1 reset      a black potion
#4151   1 active   1 reset      a heavy oak staff
#4152   1 active   1 reset      a light silver dagger
#4153   0 active   0 reset      a morning star
#4154   1 active   1 reset      a map of the second level of Moria
#4155   1 active   1 reset      a map of the third level of Moria
#5000   1 active   1 reset      a small mining pick
#5001   1 active   1 reset      a glowing suit of banded mail
#5002   1 active   1 reset      the halberd
#5003   1 active   1 reset      the amulet
#5005   1 active   1 reset      a large leg bone
#5006   0 active   0 reset      a small cactus cup
#5007   1 active   1 reset      a small wicker basket
#5008   1 active   1 reset      a small wicker basket
#5009   1 active   1 reset      a small wicker basket
#5010   1 active   1 reset      a small wicker basket
#5011   1 active   1 reset      a coil of rope
#5012   1 active   1 reset      a bunch of stakes
#5013   1 active   1 reset      an old, tattered map
#5014   1 active   1 reset      a thick padded turban
#5015   1 active   1 reset      a great pile of treasure
#5016   1 active   1 reset      a long, curved sabre
#5017   1 active   1 reset      a curved scimitar
#5018   1 active   1 reset      a long, pointed cutlass
#5019   1 active   1 reset      a pink potion
#5020   1 active   1 reset      a platinum wand
#5021   1 active   1 reset      a strange energy bow
#5022   1 active   1 reset      an encrypted scroll
#5023   1 active   1 reset      an iron bound chest
#5024   1 active   1 reset      a golden key
#5025   1 active   1 reset      a copper bracelet
#5026   1 active   1 reset      a large ruby
#5027   1 active   1 reset      a glittering diamond
#5028   1 active   1 reset      a brilliant sapphire
#5029   1 active   1 reset      a deep blue lapis lazuli
#5030   1 active   1 reset      the tiger jewel
#5031   1 active   1 reset      the red-eyed jewel
#5032   1 active   1 reset      a fiery green emerald
#5100   6 active   6 reset      a commoner's longsword
#5101   4 active   4 reset      a noble's longsword
#5102   4 active   4 reset      a snake headed whip
#5103   4 active   4 reset      a snake headed whip
#5104   4 active   6 reset      a snake headed whip
#5105   3 active   3 reset      a black longsword
#5106   0 active   0 reset      a snake headed whip
#5107   0 active   0 reset      a snake headed whip
#5108   1 active   1 reset      an iron bracer
#5109   1 active   1 reset      a pair of gauntlets
#5110   3 active   3 reset      a silvery blue wand
#5111   1 active   1 reset      a small helmet
#5112   1 active   1 reset      a small ruby ring
#5113   1 active   1 reset      a spider shaped dagger
#5114   1 active   1 reset      a small bright green hat
#5200   1 active   1 reset      a mithril vest
#5201   2 active   2 reset      a mithril helm
#5202   2 active   2 reset      a pair of mithril gauntlets
#5203   2 active   2 reset      some mithril sleeves
#5204   2 active   2 reset      a pair of mithril boots
#5205   2 active   2 reset      a set of mithril leggings
#5206   2 active   2 reset      a mithril girth
#5207   1 active   1 reset      a battered iron breast plate
#5208   1 active   1 reset      a sturdy iron shield
#5210   1 active   1 reset      a black potion
#5211   1 active   1 reset      an orange potion
#5214   3 active   3 reset      a smooth quartz ball
#5215   2 active   2 reset      a tattered scroll
#5216   1 active   1 reset      a bound scroll
#5217   1 active   1 reset      a silver flute
#5218   2 active   2 reset      a demon-faced talisman
#5219   2 active   2 reset      a chunk of venison
#5220   1 active   1 reset      a large cracked fountain
#5221   8 active   9 reset      a two-handed sword
#5222   2 active   2 reset      a black silk robe
#5223   2 active   2 reset      a dark green cloak
#5224   2 active   2 reset      an engraved ebony seal
#5225   1 active   1 reset      the desk
#5226   2 active   2 reset      an engraved ivory seal
#5227   1 active   1 reset      the glass cabinet
#5228   1 active   1 reset      a rotten arm
#5230   2 active   2 reset      a pale blue stone
#5231   2 active   2 reset      a scarlet and blue stone
#5232   1 active   2 reset      an incandescent blue stone
#5233   1 active   2 reset      a deep red stone
#5234   0 active   0 reset      a pink stone
#5235   2 active   2 reset      a pearly white stone
#5237   2 active   2 reset      a lavender and green stone
#5239   1 active   2 reset      a dull grey stone
#5241   1 active   1 reset      a pink and green stone
#5243   2 active   2 reset      a clear stone
#5250   1 active   1 reset      a mandolin
#5251   1 active   1 reset      a golden harp
#5252  13 active  13 reset      a long slim dagger
#5300  20 active  20 reset      a lamia collar
#5301   1 active   1 reset      a beautiful iron breast plate
#5302   1 active   1 reset      a green serpentine staff
#5304   1 active   1 reset      a scroll of enchantment
#5305   1 active   1 reset      a bound scroll
#5306   1 active   1 reset      a large beautiful fountain
#5307   1 active   1 reset      the curved desk
#5308   1 active   1 reset      the glass cabinet
#5309   1 active   1 reset      a mandolin
#5310   1 active   1 reset      a golden harp
#5311   1 active   1 reset      a silver flute
#5312   0 active   0 reset      a green potion
#5313   1 active   1 reset      some bluish herbs
#5314   1 active   1 reset      some purplish herbs
#5315   1 active   1 reset      some grayish herbs
#5316   1 active   1 reset      some orangish herbs
#5317   8 active   8 reset      an imperial sword
#5318   8 active   8 reset      an imperial mace
#5319  13 active  16 reset      an imperial chest plate
#5320   7 active   7 reset      an imperial shield
#5321  10 active  12 reset      an imperial cloak
#5322   1 active   1 reset      an imperial helm
#5323   1 active   1 reset      a pair of imperial plate leggings
#5324   2 active   2 reset      a pair of imperial plate boots
#5325   2 active   2 reset      a pair of imperial plate gloves
#5326   1 active   1 reset      a pair of imperial plate sleeves
#5327   8 active   8 reset      an imperial cape
#5328   6 active   6 reset      an imperial belt
#5329   5 active   5 reset      an imperial metal bracer
#5330   5 active   5 reset      an imperial city guard signet ring
#5331   2 active   2 reset      an imperial war banner
#5332   1 active   1 reset      a two-handed sword
#6000   1 active   1 reset      a lumber axe
#6001   1 active   1 reset      a chequered shirt
#6002   1 active   1 reset      a pair of leather boots
#6003   1 active   1 reset      a fireplace
#6005   1 active   1 reset      a wooden chest
#6006   1 active   1 reset      a small brass key
#6007   1 active   1 reset      a heap of silver coins
#6010   1 active   1 reset      some blackberries
#6011   3 active   3 reset      a mushroom
#6013   2 active   2 reset      the barrel
#6102   1 active   1 reset      a colossal tree
#6103   1 active   1 reset      a long, grey branch
#6104   1 active   1 reset      a long, grey branch
#6105   1 active   1 reset      a long, grey branch
#6106   3 active   3 reset      a toadstool
#6107   1 active   1 reset      a toadstool
#6110   1 active   1 reset      a yellow potion
#6111   1 active   1 reset      a large round shield
#6112   1 active   1 reset      an iron crown
#6114   1 active   1 reset      an iron ring
#6155   1 active   1 reset      the morning star
#6303   1 active   1 reset      a pontiff's headdress
#6304   2 active   2 reset      a black knight's visor
#6308   1 active   1 reset      a big pile of coins
#6309   4 active   4 reset      a blue potion
#6502   3 active   3 reset      a deep green key
#6504  10 active  10 reset      a hammer
#6505   6 active   6 reset      dwarven plate mail
#6506   2 active   2 reset      long, black stick
#6507   4 active   4 reset      long, black stick
#6508   4 active   4 reset      dwarven club
#6509   4 active   4 reset      a two-handed dwarven axe
#6510   2 active   2 reset      a dwarven helmet
#6511   2 active   2 reset      a dwarven golden ring
#6512   3 active   3 reset      dwarven gloves
#6513   1 active   1 reset      a note
#6514   1 active   1 reset      a castle key
#6516   1 active   1 reset      a mine key
#6517   1 active   1 reset      a chunk of coal
#6518   1 active   1 reset      a mining pick
#6519   2 active   2 reset      a box of birth control pills
#6520   1 active   1 reset      a map of Castle Strangelove
#6600   7 active   7 reset      a toy axe
#6601   1 active   1 reset      a pink ice ring
#6621   1 active   1 reset      a linen robe
#6622   1 active   1 reset      a broom
#6644   1 active   1 reset      a juicy steak
#6645   1 active   1 reset      a rotten steak
#6646   2 active   2 reset      an amber potion
#6647   4 active   5 reset      a toy gun
#7190   1 active   1 reset      a glinting ring of silver
#7200   1 active   1 reset      the devil rod
#7201   1 active   1 reset      the large mace
#7202   2 active   2 reset      the small mace
#7203   1 active   1 reset      a purple cloak
#7204   1 active   1 reset      an neon blue potion
#7205   1 active   1 reset      a black key
#7206   1 active   1 reset      a strange white skull
#7208   4 active   4 reset      a small stick
#7209   2 active   3 reset      a pair of muddy boots
#7210   0 active   0 reset      a huge treasure
#7211   9 active  10 reset      a short sword
#7216   1 active   1 reset      a red dragon claw
#7217   1 active   1 reset      a silvery breast plate
#7218   1 active   1 reset      some silvery leg plates
#7219   1 active   1 reset      a pair of silvery gloves
#7220   1 active   1 reset      a silvery helmet
#7221   1 active   1 reset      the shield of the rose
#7222   1 active   1 reset      a pair of silvery boots
#7223   1 active   1 reset      some silvery arm plates
#7224   1 active   1 reset      a white cloak
#7298   1 active   1 reset      a huge treasure
#7299   0 active   0 reset      a short sword
#7300   1 active   1 reset      a backpack
#7301   0 active   0 reset      a large beltpouch
#7303   1 active   1 reset      the Red DragonOrb
#7304   1 active   1 reset      a red dragon torso
#7305   1 active   1 reset      red dragonscale leggings
#7306   1 active   1 reset      a pair of red dragon claws
#7307   1 active   1 reset      a red dragonhelm
#7308   1 active   1 reset      the red dragon shield
#7309   1 active   1 reset      a pair of a red dragon's rear claws
#7310   1 active   1 reset      red dragon arm guards
#7700   1 active   1 reset      a massive slate-grey sledgehammer
#7701   0 active   0 reset      a violet scroll
#7702   1 active   1 reset      a black etched tablet
#7703   4 active   4 reset      a scroll with githyanki writings on it
#7704   2 active   2 reset      a small demon's amulet
#7705   1 active   1 reset      a devilish talisman
#7706   8 active   8 reset      a silvery knife
#7707   4 active   4 reset      a silvery dagger
#7708   6 active  10 reset      an extremely sharp and thin sword
#7709   4 active   4 reset      a thin two-handed sword
#7710   4 active   4 reset      a silvery sword
#7711   1 active   1 reset      an iron barbed flail
#7712   1 active   1 reset      the unholy sword of the githyanki
#7713   1 active   1 reset      a brightly flaming stone
#7714   4 active   4 reset      some astral powder
#7715  10 active  14 reset      a splint mail vest
#7716   4 active   4 reset      a splint mail skirt
#7717   4 active   4 reset      a pair of splint mail sleeves
#7718   2 active   2 reset      a pair of ornately designed gauntlets
#7719   1 active   1 reset      a decaying vest made from cracked leather
#7720   0 active   0 reset      a violet potion
#7721   3 active   3 reset      a vial of murky fluid
#7722   2 active   2 reset      a silvery-colored potion
#7723   0 active   0 reset      a tasty-looking chocolate mint
#7724   1 active   1 reset      a black pentagram
#7725   1 active   1 reset      a rotting pouch
#7800   8 active   8 reset      elven chainmail
#7801  10 active  13 reset      elven boots
#7802  25 active  25 reset      an elven longsword
#7803  12 active  13 reset      a brown cloak
#7804   1 active   1 reset      a key
#7805   1 active   1 reset      a key
#7806   3 active   3 reset      a gold ring
#7807   1 active   1 reset      a quarterstaff
#7808   1 active   1 reset      a potion
#7809   1 active   1 reset      a potion
#7810   1 active   1 reset      a potion
#7811   1 active   1 reset      a potion
#7812   1 active   1 reset      a potion
#7813   1 active   1 reset      a potion
#7814   1 active   1 reset      a potion
#7815   2 active   2 reset      a potion
#7816   1 active   1 reset      a potion
#7817   1 active   1 reset      a scroll
#7818   1 active   1 reset      a scroll
#7819   1 active   1 reset      a scroll
#7820   2 active   2 reset      a scroll
#7821   1 active   1 reset      a scroll
#7822   1 active   1 reset      a scroll
#7823   2 active   2 reset      a scroll
#7824   1 active   1 reset      the Rod of Neutrality
#7825   2 active   2 reset      a quarterstaff
#7909   1 active   1 reset      a huge treasure
#7910   1 active   1 reset      a wooden chest
#7911   1 active   1 reset      a small brass key
#8000   1 active   1 reset      a spit gun
#8001   3 active   3 reset      a set of knee pads
#8002   1 active   1 reset      a stooky gland
#8003   2 active   2 reset      a lawgiver
#8004   1 active   1 reset      the magnetically shielded safe
#8005   1 active   1 reset      a code box
#8006   2 active   2 reset      a bashball bat
#8007   1 active   1 reset      the vibroblade
#8008   1 active   1 reset      a Hoover vacuum cleaner
#8009   7 active   7 reset      a knife
#8010   1 active   1 reset      a wet noodle
#8011   3 active   3 reset      a Judge's club
#8012   1 active   1 reset      a vault key
#8013   1 active   1 reset      a key card
#8014   2 active   2 reset      a Judge's club
#8015   1 active   1 reset      a shock club
#8016   2 active   2 reset      a police stun stick
#8301   5 active   5 reset      a long spear
#8302   2 active   2 reset      a dark horned helmet
#8303   1 active   1 reset      a suit of chainmail
#8306   1 active   1 reset      a huge, wicked-looking scythe
#8307   5 active   5 reset      a murky green potion
#8308   1 active   1 reset      a rusty claymore
#8600   1 active   1 reset      morris bells
#8601   2 active   2 reset      a morris handkerchief
#8602   1 active   1 reset      a morris sash
#8603   1 active   1 reset      a morris staff
#8700   3 active   3 reset      an egyptian mace
#8701   3 active   3 reset      sand-colored robes
#8702   1 active   1 reset      an obsidian dirk
#8703   1 active   1 reset      a dirty cloth turban
#8704   4 active   4 reset      some cloth wrappings
#8705   1 active   1 reset      a bottle of embalming fluid
#8706   1 active   1 reset      a jar of formaldehyde
#8707   1 active   1 reset      a small hot ball of fire
#8708   1 active   2 reset      a stone scimitar
#8709   0 active   1 reset      a stone key
#8710   1 active   1 reset      a mighty stone sarcophagus
#8711   1 active   1 reset      some ancient dust
#8712   1 active   1 reset      a small emerald scarab
#8713   1 active   1 reset      the lamp
#8714   1 active   1 reset      an ankh
#8715   1 active   1 reset      a book of riddles
#8716   1 active   1 reset      a lion's paw
#8717   1 active   1 reset      the answer
#8718   1 active   1 reset      the treasure of the sphinx
#8719   1 active   1 reset      a pile of sand
#8720   1 active   1 reset      the curse of the mummy
#8721   2 active   2 reset      a small elixir
#8722   1 active   1 reset      a golden mask
#8723   1 active   1 reset      the diamond
#8724   1 active   1 reset      a blazing sun wand
#8725   1 active   1 reset      a sandy-colored ring
#8726   1 active   1 reset      a small golden sphinx
#8727   1 active   1 reset      a pair of sphinxian leggings
#8901   2 active   2 reset      a closet
#8902   1 active   2 reset      a spice jar
#8903   1 active   1 reset      some black powder
#8904   1 active   1 reset      some small yellow kernels
#8905   1 active   1 reset      a crumpled wad of paper
#8910   4 active   4 reset      a wooden staff
#8911   2 active   2 reset      a brown robe
#8913   2 active   2 reset      some bluish herbs
#8914   2 active   2 reset      some purplish herbs
#8915   1 active   1 reset      some blackish herbs
#8916   2 active   2 reset      some grayish herbs
#8917   1 active   1 reset      some reddish herbs
#8918   2 active   2 reset      some orangish herbs
#8919   2 active   2 reset      some pinkish herbs
#9000   1 active   1 reset      THE long sword
#9001   1 active   1 reset      a luminescent moonstone
#9101   0 active   0 reset      a pair of winged boots
#9102   1 active   1 reset      A carved bronze bracer
#9103   1 active   1 reset      an ornate brooch
#9104   1 active   1 reset      magenta potion
#9105   1 active   1 reset      an ancient illustrated parchment
#9201   1 active   1 reset      the earth ring
#9202   1 active   1 reset      a stoney breastplate
#9203   1 active   1 reset      a fiery dagger
#9204   1 active   1 reset      a flame red cape
#9205   1 active   1 reset      the wind boots
#9206   1 active   1 reset      a hurricane helmet
#9207   1 active   1 reset      a sparking lightning sword
#9208   1 active   1 reset      an electric shield
#9209   1 active   1 reset      an icy girth
#9210   1 active   1 reset      a waterfall cloak
#9211   1 active   1 reset      an elemental amulet
#9212   1 active   1 reset      an elemental bracelet
#9213   0 active   1 reset      a platinum arm band
#9214   0 active   1 reset      some platinum leg bands
#9215   4 active   4 reset      elemental wand of fire
#9216   2 active   2 reset      an ice staff
#9217   2 active   2 reset      an elemental rod of earthquake
#9218   3 active   3 reset      elemental wand of wind and air
#9219   2 active   2 reset      elemental wand of lightning
#9220   2 active   2 reset      a stone club
#9221   1 active   1 reset      a lodestone
#9222   1 active   1 reset      a lava lamp
#9223   1 active   1 reset      an energy scroll
#9224   2 active   2 reset      a water jug
#9225   3 active   3 reset      magic dust
#9226   1 active   1 reset      a flame lance
#9227   1 active   1 reset      an icicle
#9228   1 active   1 reset      the avalanche
#9229   1 active   1 reset      the morning star
#9230   1 active   1 reset      the Shock Whip
#9231   2 active   2 reset      anti-cyclops elixir
#9301   4 active   4 reset      a comet's tail
#9302   1 active   1 reset      the Titanic Arm plates of Hercules
#9304   1 active   1 reset      the Titanic Belt of Orion
#9305   1 active   1 reset      an ugly skull of Draco
#9306   1 active   1 reset      the Titanic Fleece of Aries
#9307   1 active   1 reset      the Titanic Hoof of Taurus
#9308   1 active   1 reset      the Titanic Mask of Gemini
#9309   1 active   1 reset      the Titanic Shell of Cancer
#9310   1 active   1 reset      the Titanic Skin of Leo
#9311   1 active   1 reset      the Titanic Bracelet of Virgo
#9312   1 active   1 reset      the Titanic Scale of Libra
#9313   1 active   1 reset      the Titanic Scale of Libra
#9314   1 active   1 reset      the Sting of Scorpio
#9315   1 active   1 reset      the Arrow of Sagittarius
#9316   1 active   1 reset      the Titanic Bow of Sagittarius
#9317   1 active   1 reset      the Titanic Horns of Capricorn
#9318   1 active   1 reset      the Ancient Vessel of Aquarius
#9319   1 active   1 reset      the Titanic Tail of Pisces
#9320   1 active   1 reset      the Ring of Dignity
#9321   1 active   1 reset      the Sceptre of Might
#9322   1 active   1 reset      the ring of the universe
#9323   1 active   1 reset      the Great Dipper of the Skies
#9324   1 active   1 reset      a spring shoot
#9325   1 active   1 reset      a summer flower
#9326   1 active   1 reset      an autumn leaf
#9327   1 active   1 reset      a winter branch
#9328   1 active   1 reset      chains of Andromeda
#9500   1 active   1 reset      the palace key of New Thalos
#9501   1 active   1 reset      the Key to the City of New Thalos
#9503   1 active   1 reset      a morningstar
#9504   1 active   1 reset      an awl-pike
#9505   1 active   1 reset      a bardiche
#9506   1 active   1 reset      a bec de corbine
#9507   1 active   1 reset      a bill-guisarme
#9508   1 active   1 reset      a fauchard
#9509   1 active   1 reset      a glaive
#9510   1 active   1 reset      a guisarme
#9511   1 active   1 reset      a sickle
#9512   1 active   1 reset      a two-handed bastard sword
#9513   4 active  10 reset      a scimitar
#9514   1 active   1 reset      a rapier
#9515   2 active   2 reset      a suit of banded mail
#9516   1 active   1 reset      a suit of brigandine
#9517   1 active   1 reset      a suit of field plate
#9518   1 active   1 reset      a suit of ringmail
#9519  13 active  13 reset      a suit of splintmail
#9520   1 active   1 reset      a wooden shield
#9521  13 active  13 reset      a splinted shield
#9522   1 active   1 reset      a buckler
#9523   1 active   1 reset      a leather jacket
#9524   1 active   1 reset      a pair of leather sleeves
#9525   1 active   1 reset      a leather cap
#9526   1 active   1 reset      a pair of leather pants
#9527   1 active   1 reset      a pair of leather gloves
#9528   1 active   1 reset      a pair of padded leather boots
#9529   1 active   1 reset      a studded leather jacket
#9530   1 active   1 reset      a pair of studded leather sleeves
#9531   1 active   1 reset      a pair of studded leather pants
#9532   1 active   1 reset      a pair of studded leather gloves
#9533   1 active   1 reset      a leather shield
#9534   1 active   1 reset      a sack
#9535   1 active   1 reset      an oil lamp
#9536   1 active   1 reset      a backpack
#9537   1 active   1 reset      a basket
#9538   1 active   1 reset      a belt pouch
#9539   1 active   1 reset      a candle
#9540   1 active   1 reset      a hunk of cheese
#9541   1 active   1 reset      a bread
#9542   1 active   1 reset      some dry rations
#9543   1 active   1 reset      some iron rations
#9545   1 active   1 reset      some nuts
#9546   1 active   1 reset      a belt
#9547   1 active   1 reset      a pair of hiking boots
#9548   1 active   1 reset      a fur cloak
#9549   1 active   1 reset      a girdle
#9550   1 active   1 reset      a pair of hose
#9551   1 active   1 reset      a common robe
#9552   1 active   1 reset      an embroidered robe
#9553   1 active   1 reset      a pair of sandles
#9554   1 active   1 reset      a sash
#9555   1 active   1 reset      a silk jacket
#9556   1 active   1 reset      an egg
#9557   1 active   1 reset      a carrot
#9558   1 active   1 reset      a tomato
#9559   1 active   1 reset      a fig
#9560   1 active   1 reset      some dates
#9561   1 active   1 reset      a leg of lamb
#9562   1 active   1 reset      a side of beef
#9563   1 active   1 reset      a whole chicken
#9564   1 active   1 reset      a salted herring
#9565   1 active   1 reset      a mussel
#9567   1 active   1 reset      a glass of blue oasis
#9568   1 active   1 reset      a glass of wine
#9569   1 active   1 reset      a bottle of grog
#9570   1 active   1 reset      a glowing blue vial
#9571   1 active   1 reset      a deep-green potion
#9572   1 active   1 reset      a crystal clear potion
#9573   1 active   1 reset      an off white potion
#9574   1 active   1 reset      a dark blue potion
#9575   1 active   1 reset      a flaming scorpion
#9576   1 active   1 reset      a barrel of beer
#9577   1 active   1 reset      a shot
#9578   1 active   1 reset      a scroll of recall
#9579   1 active   1 reset      a grey-silver wand
#9580   0 active   0 reset      a wand of glinting yellow
#9581   1 active   1 reset      a wand of oak
#9582   1 active   1 reset      a pink wand
#9583   1 active   1 reset      a pair of sewing shears
#9584   1 active   1 reset      a meat cleaver
#9585   1 active   1 reset      a fountain pen
#9586   2 active   2 reset      a sledge hammer
#9587   1 active   1 reset      a horse shoe
#9588   1 active   1 reset      a saddle
#9589   1 active   1 reset      a riding crop
#9590   2 active   2 reset      a chessboard
#9591   1 active   1 reset      a sesame seed
#9592   0 active   0 reset      something
#9593   1 active   1 reset      the jail key
#9594   0 active   0 reset      the dungeon key
#9595   0 active   0 reset      a tie-dye shirt
#9596   0 active   0 reset      a pair of Bugle Boy jeans
#9597   0 active   0 reset      a pair of Reebok Pumps
#9598   1 active   1 reset      the Daemon Claw
#9599   1 active   1 reset      the wolverine claw
#9600   1 active   1 reset      the halberd
#9601   1 active   1 reset      a fountain
#9602   1 active   1 reset      a beautiful white pearl
#10401   2 active   2 reset      a wicked-looking trident
#10402   1 active   1 reset      a black leather whip
#10403   1 active   1 reset      a hickey maker
#10404   1 active   1 reset      a black-hilted sword called "Farslayer"
#10405   1 active   1 reset      the angel's skull
#10406   2 active   2 reset      some rotting flesh
#10407   2 active   2 reset      the Vorpal Blade
#10408   1 active   1 reset      a flaming claw
#10409   3 active   3 reset      a demonskin
#10410   3 active   3 reset      demon teeth
#10411   2 active   2 reset      some burning flesh
#10412   3 active   3 reset      a rivet gun
#10413   1 active   1 reset      a circular saw
#10414   1 active   1 reset      a box of matches
#10415   1 active   1 reset      a bloody black talon
#10416   1 active   1 reset      jar of blood
#10417   1 active   1 reset      hell hound teeth
#10418   1 active   1 reset      an icy bottle
#10419   1 active   1 reset      an ice spear
#10420   2 active   2 reset      a large meat hook
#10421   2 active   2 reset      some meat
#10422   1 active   1 reset      the blueprint
#10423   2 active   2 reset      an electric eraser
#10424   1 active   1 reset      spectacles
#10425   1 active   1 reset      an unholy symbol
#10426   1 active   1 reset      unholy robes
#10427   1 active   1 reset      the sharp teeth of a lawyer
#10428   1 active   1 reset      a golden ring
#10429   1 active   1 reset      an engagement ring
#10430   1 active   1 reset      a prenuptual agreement
#10431   3 active   3 reset      an ionic torque wrench
#10432   1 active   1 reset      a figurine of a horse
#10433   1 active   1 reset      a figurine of a winged horse
#10434   1 active   1 reset      a figurine of a nightmare
#10435   1 active   1 reset      a figurine of a black dragon
#10436   1 active   1 reset      a figurine of a red dragon
#10437   1 active   1 reset      a figurine of a white dragon
#10438   1 active   1 reset      a figurine of a green dragon
#10439   1 active   1 reset      a figurine of a blue dragon
#10440   1 active   1 reset      a geiger counter
#10441   1 active   1 reset      a photon-displacement matrix
#10442   3 active   3 reset      a black jumpsuit
#10443   1 active   1 reset      an antacid pill
#10444   2 active   2 reset      a manes' claws
#10445   2 active   2 reset      a welding torch
#10446   1 active   1 reset      a blond wig
#10447   3 active   3 reset      a yellow jumpsuit
#10448   1 active   1 reset      a cleaver
#10449   1 active   1 reset      a precious fire opal
#10450   1 active   1 reset      a hellstone

```

</details>

### Step 309: `Harnessimp: guild`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: guild <char> <cln name>

<<20>>
```

</details>

### Step 310: `Harnessimp: guild viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: guild <char> <cln name>

<<20>>
```

</details>

### Step 311: `Harnessimp: guild nosuchone rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't playing.

<<20>>
```

</details>

### Step 312: `Harnessimp: guild viewer bogusclan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such clan exists.

<<20>>
```

</details>

### Step 313: `Harnessimp: whois viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Mag] Viewer the Renamed

<<20>>
```

</details>

### Step 314: `Harnessimp: guild viewer loner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a loner.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

You are now a loner.

<<23>>
```

</details>

### Step 315: `Harnessimp: whois viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Mag] [ Loner ] Viewer the Renamed

<<20>>
```

</details>

### Step 316: `Harnessimp: guild viewer none`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now clanless.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

You are now a member of no clan!

<<23>>
```

</details>

### Step 317: `Harnessimp: whois viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Mag] Viewer the Renamed

<<20>>
```

</details>

### Step 318: `Harnessimp: guild monster loner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a loner.

<<20>>
```

</details>

### Step 319: `Harnessimp: guild viewer loner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a loner.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

You are now a loner.

<<23>>
```

</details>

### Step 320: `Harnessimp: guild viewer n`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now clanless.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

You are now a member of no clan!

<<23>>
```

</details>

### Step 321: `Harnessimp: whois viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Mag] Viewer the Renamed

<<20>>
```

</details>

### Step 322: `Viewer: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (9 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Nearby the Swordpupil
[ 1  Human War] Farer the Swordpupil
[ 1   Elf  Mag] Viewer the Renamed
[58  Human SUP] Lowgod the Supreme Master of War
[60  Human IMP] Harnessimp the Swordpupil

Players found: 5

<<23>>
```

</details>

### Step 323: `Harnessimp: penalty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread penalties.

<<20>>
```

</details>

### Step 324: `Harnessimp: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no penalties for you.

<<20>>
```

</details>

### Step 325: `Lowgod: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no penalties for you.

<<31>>
```

</details>

### Step 326: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 339, port 339.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 327: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Allowed in this run

- 44.1 and 103.1 (`memory`, the help count): PORT-DESIGN under "Port-only helps".
- 44.2 and 103.2 (`memory`, stock's "Strings" and "Perms" lines): PORT-DESIGN under "Environment numbers" (ruled 2026-10-13 for Task 16). The "(in use)" count, after the loads and after the purges, matches.
- 308.1 (dump's mem.dmp): PORT-DESIGN under "Environment numbers" (ruled 2026-10-13 for Task 16): "neither are the byte sizes and free counts in `dump`'s mem.dmp". Each stock line, with its "(N bytes)" and ", N free (N bytes)" fields taken off, equals the port's line, so every count matches (a DumpSizesAllow checks it). mob.dmp and obj.dmp are the same on both.

### Notes

- No DIVERGENCE.
- Fix round 1 (review I1, I2, M4, M7, M8): Viewer's invisible flag comes off while the imp's holylight is on, so the cleanup, both `pecho viewer` forms and every guild form reach their own branch: "No such clan exists.", "They are now a loner.", "They are now clanless." (for `none` and `n`), each followed by `whois viewer`. Lowgod's clone at trust 55 holds the small sword and not the level-30 long sword (obj_check in recursive_clone, act_wiz.c 2294-2309). The wimpy monster wears a helmet before `clone wimpy`, and `look wimpy` shows the clone wearing it (2409-2419). `practice` shows the dagger at 75 before `set spell viewer all 40`. `peace` ends the fight the aggressive flag starts.
- Planted divergences (Diff Protocol step 7; a wrapper port process, no tracked file changed), each reported by its sweep: guild's "none" text and its effect (the clan left in place: whois shows "[ Loner ]"), guild's "No such clan exists" text, guild's loner text, recursive_clone ignoring obj_check (the clone shows the long sword), mob.dmp's live count for the monster, and memory's "(in use)" count.
