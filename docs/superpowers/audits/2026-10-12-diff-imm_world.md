# Differential run: `imm_world`

| | |
|---|---|
| Scenario | `imm_world` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 4d7e1ac |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12, 14, 89 |
| Steps | 305, 553 passes |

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
| 44 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 45 | Harnessimp: rngseed 1802 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: clone | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: clone obj nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: clone mob nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: clone nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: clone obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: clone bag | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: clone object pit | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: clone mob viewer | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: clone character monster | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: clone wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: look in 2.bag | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: owhere potion | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: owhere bag | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: mwhere monster | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: load obj 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: load obj 3022 | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: put scimitar 3.bag | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: put long 3.bag | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: drop 3.bag | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: drop scimitar | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: load mob 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: trust lowgod 55 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Lowgod: clone obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Lowgod: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Lowgod: clone obj scimitar | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Lowgod: clone mob acolyte | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Lowgod: clone mob wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: trust lowgod 0 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 79 | Harnessimp: rngseed 1803 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: purge nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: purge harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: purge 2.monster | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Lowgod: purge harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: purge nearby | 1 (prompt) / 1 (prompt) |  | same |
| 88 | step 2 | 2 / 2 |  | same |
| 89 | login Nearby | 13 / 13 |  | telnet |
| 90 | Nearby: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Nearby: look | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 350 / 350 | same |
| 93 | Harnessimp: rngseed 1804 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: set | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: set bogus | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: set char | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: set char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: set char viewer str | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: set char nosuchone str 18 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: set char viewer str 2 | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: set char viewer str 30 | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: set char viewer str 17 | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: set char viewer int 30 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: set char viewer int 16 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: set char viewer wis 30 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: set char viewer wis 15 | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: set char viewer dex 2 | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: set char viewer dex 16 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: set char viewer con 30 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: set char viewer con 17 | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: set char viewer sex 3 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: set char viewer sex 2 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: set char viewer class bogus | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: set char viewer class mage | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: set char viewer level 10 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: set char viewer gold 123 | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: set char viewer silver 45 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: set char viewer hp -11 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: set char viewer hp 500 | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: set char viewer mana 30001 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: set char viewer mana 400 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: set char viewer move 300 | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: set char viewer practice 251 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: set char viewer practice 12 | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: set char viewer train 51 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: set char viewer train 7 | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: set char viewer align 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: set char viewer align -350 | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: set char viewer thirst 101 | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: set char viewer thirst 20 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: set char viewer drunk 5 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: set char viewer full 30 | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: set char viewer hunger -2 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: set char viewer hunger 40 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: set char viewer race bogus | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: set char viewer race dragon | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: set char viewer race elf | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: set char viewer group 3 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: set char viewer bogusfield 3 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: set mob monster class mage | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: set mob monster level 61 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: set mob monster level 12 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: set mob monster thirst 10 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: set mob monster group 7 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: set mob monster race dragon | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: set mob monster sex 1 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: set mob monster hp 250 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: stat char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: stat mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Viewer: score | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 607 / 607 | same |
| 153 | Harnessimp: rngseed 1805 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: set obj | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: set obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: set obj nosuchthing v0 1 | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: set obj bag v0 100 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: set obj bag value1 7 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: set obj bag v2 3 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: set obj bag value3 4 | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: set obj bag v4 5 | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: set obj bag extra 64 | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: set obj bag wear 16385 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: set obj bag level 9 | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: set obj bag weight 12 | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: set obj bag cost 77 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: set obj bag timer 30 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: set obj bag bogusfield 1 | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: stat obj bag | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: set room | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: set room 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: set room 99999 flags 0 | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: set room 3700 flags abc | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: set room 3700 sector 3 | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: set room 3700 flags 8 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: set room 3700 bogusfield 1 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: set skill | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: set skill viewer | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: set skill viewer dagger | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: set skill nosuchone dagger 50 | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: set skill monster dagger 50 | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: set skill viewer nosuchskill 50 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: set skill viewer dagger abc | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: set skill viewer dagger 101 | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: set skill viewer dagger 75 | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: set spell viewer all 40 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Viewer: skills | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Viewer: spells | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: set room 3700 flags 12 | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: set room 3700 sector 0 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 448 / 448 | same |
| 194 | Harnessimp: rngseed 1806 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: string | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: string char | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: string char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: string char viewer title | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: string char nosuchone short A nobody | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: string char viewer name Newname | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: string char viewer title the Renamed | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: string char viewer short a strung viewer | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: string char viewer long A strung viewer stands here. | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: string char viewer description A viewer, strung by an imp. | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: string char viewer spec spec_fido | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: string mob monster name monster strung | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: string mob monster short the strung monster | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: string mob monster long The strung monster is here. | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: string mob monster desc A strung monster. | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: string mob monster title the Monster | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: string mob monster spec spec_nothing | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: string mob monster spec spec_fido | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: string mob monster bogusfield x | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: string obj nosuchthing short x | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: string obj bag name bag strung | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: string obj bag short a strung bag | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: string obj bag long A strung bag lies here. | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: string obj bag ed | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: string obj bag extended strung A strung extra description. | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: string obj bag bogusfield x | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: string bogus viewer name x | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: look strung | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: stat mob strung | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: stat obj strung | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Viewer: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 442 / 442 | same |
| 230 | Harnessimp: rngseed 1807 | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: flag | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: flag mob | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: flag mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: flag mob monster act | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: flag obj bag extra glow | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: flag mob nosuchone act sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: flag mob monster bogus sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: flag mob monster act +aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: flag mob monster act + aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: flag mob monster act - aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: flag mob monster act = sentinel scavenger | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: flag mob monster act nosuchflag | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: flag mob monster act scavenger | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: flag mob monster aff + sanctuary | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: flag mob monster imm + fire | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: flag mob monster res + cold | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: flag mob monster vuln + light | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: flag mob monster form - edible | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: flag mob monster parts + wings | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: flag mob monster comm + quiet | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: flag mob monster plr + killer | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: flag char viewer act + sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: flag char viewer form + edible | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: flag char viewer parts + wings | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: flag char viewer comm + quiet | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: flag char viewer comm - quiet | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: flag char viewer plr holylight | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: flag char viewer aff + flying | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: stat mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: stat char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: flag char viewer aff + invisible | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: flag char viewer aff - invisible | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: flag char viewer aff - flying | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: flag char viewer plr holylight | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1289 / 1289 | same |
| 271 | Harnessimp: rngseed 1808 | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: echo | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: echo A local echo. | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: gecho | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: gecho A global echo. | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: zecho | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: zecho A zone echo. | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: pecho | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: pecho viewer | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: pecho nosuchone Hello. | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: pecho viewer A personal echo. | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: pecho lowgod A personal echo to a god. | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: pecho monster An echo to a mob. | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Lowgod: echo A lower local echo. | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Lowgod: gecho A lower global echo. | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Lowgod: zecho A lower zone echo. | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Lowgod: pecho harnessimp A lower personal echo. | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Lowgod: pecho viewer A lower echo to a mortal. | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 865 / 865 | same |
| 290 | Harnessimp: rngseed 1809 | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: dump | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: guild | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: guild viewer | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: guild nosuchone rom | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: guild viewer bogusclan | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: guild viewer loner | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: guild viewer none | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: guild monster loner | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: guild viewer n | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: penalty | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Lowgod: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1306 / 1306 | same |
| 305 | final drain | 169 / 169 |  | same |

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

### Step 44: `Harnessimp: rngstat`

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

### Step 45: `Harnessimp: rngseed 1802`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1802.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Harnessimp: clone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Clone what?

<<20>>
```

</details>

### Step 47: `Harnessimp: clone obj nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't see that here.

<<20>>
```

</details>

### Step 48: `Harnessimp: clone mob nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't see that here.

<<20>>
```

</details>

### Step 49: `Harnessimp: clone nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't see that here.

<<20>>
```

</details>

### Step 50: `Harnessimp: clone obj bag`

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

### Step 51: `Harnessimp: clone bag`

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

### Step 52: `Harnessimp: clone object pit`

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

### Step 53: `Harnessimp: clone mob viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can only clone mobiles.

<<20>>
```

</details>

### Step 54: `Harnessimp: clone character monster`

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

### Step 55: `Harnessimp: clone wimpy`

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

### Step 56: `Harnessimp: inventory`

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

### Step 57: `Harnessimp: look in bag`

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

### Step 58: `Harnessimp: look in 2.bag`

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

### Step 59: `Harnessimp: owhere potion`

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
 38) magenta potion is carried by someone [Room 9123]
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

### Step 60: `Harnessimp: owhere bag`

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

### Step 61: `Harnessimp: mwhere monster`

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

### Step 62: `Viewer: look`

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

### Step 63: `Harnessimp: load obj 3032`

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

### Step 64: `Harnessimp: load obj 3005`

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

### Step 65: `Harnessimp: load obj 3022`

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

### Step 66: `Harnessimp: put scimitar 3.bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It won't fit.

<<20>>
```

</details>

### Step 67: `Harnessimp: put long 3.bag`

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

### Step 68: `Harnessimp: drop 3.bag`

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

### Step 69: `Harnessimp: drop scimitar`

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

### Step 70: `Harnessimp: load mob 3700`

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

### Step 71: `Harnessimp: trust lowgod 55`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 72: `Lowgod: clone obj bag`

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

### Step 73: `Lowgod: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text
A bag holds:
     a yellow potion of see invisible
     a long sword

<<20>>
```

</details>

### Step 74: `Lowgod: clone obj scimitar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Your powers are not great enough for such a task.

<<20>>
```

</details>

### Step 75: `Lowgod: clone mob acolyte`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Your powers are not great enough for such a task.

<<20>>
```

</details>

### Step 76: `Lowgod: clone mob wimpy`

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

### Step 77: `Harnessimp: trust lowgod 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 78: `Harnessimp: rngstat`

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

### Step 79: `Harnessimp: rngseed 1803`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1803.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 80: `Harnessimp: purge nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 81: `Harnessimp: purge harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ho ho ho.

<<20>>
```

</details>

### Step 82: `Harnessimp: purge 2.monster`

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

### Step 83: `Lowgod: purge harnessimp`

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

### Step 84: `Harnessimp: drop all`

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

### Step 85: `Harnessimp: purge`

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

### Step 86: `Viewer: look`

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

### Step 87: `Harnessimp: purge nearby`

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

### Step 88: `step 2`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 89: `login Nearby`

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

### Step 90: `Nearby: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 91: `Nearby: look`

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

### Step 92: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 350, port 350.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 93: `Harnessimp: rngseed 1804`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1804.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 94: `Harnessimp: load mob 3702`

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

### Step 95: `Harnessimp: set`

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

### Step 96: `Harnessimp: set bogus`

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

### Step 97: `Harnessimp: set char`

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

### Step 98: `Harnessimp: set char viewer`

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

### Step 99: `Harnessimp: set char viewer str`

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

### Step 100: `Harnessimp: set char nosuchone str 18`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 101: `Harnessimp: set char viewer str 2`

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

### Step 102: `Harnessimp: set char viewer str 30`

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

### Step 103: `Harnessimp: set char viewer str 17`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 104: `Harnessimp: set char viewer int 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Intelligence range is 3 to 18.

<<20>>
```

</details>

### Step 105: `Harnessimp: set char viewer int 16`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 106: `Harnessimp: set char viewer wis 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Wisdom range is 3 to 18.

<<20>>
```

</details>

### Step 107: `Harnessimp: set char viewer wis 15`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 108: `Harnessimp: set char viewer dex 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Dexterity range is 3 to 18.

<<20>>
```

</details>

### Step 109: `Harnessimp: set char viewer dex 16`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 110: `Harnessimp: set char viewer con 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Constitution range is 3 to 18.

<<20>>
```

</details>

### Step 111: `Harnessimp: set char viewer con 17`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 112: `Harnessimp: set char viewer sex 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Sex range is 0 to 2.

<<20>>
```

</details>

### Step 113: `Harnessimp: set char viewer sex 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 114: `Harnessimp: set char viewer class bogus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Possible classes are: mage cleric thief warrior.

<<20>>
```

</details>

### Step 115: `Harnessimp: set char viewer class mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 116: `Harnessimp: set char viewer level 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on PC's.

<<20>>
```

</details>

### Step 117: `Harnessimp: set char viewer gold 123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 118: `Harnessimp: set char viewer silver 45`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 119: `Harnessimp: set char viewer hp -11`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Hp range is -10 to 30,000 hit points.

<<20>>
```

</details>

### Step 120: `Harnessimp: set char viewer hp 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 121: `Harnessimp: set char viewer mana 30001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Mana range is 0 to 30,000 mana points.

<<20>>
```

</details>

### Step 122: `Harnessimp: set char viewer mana 400`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 123: `Harnessimp: set char viewer move 300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 124: `Harnessimp: set char viewer practice 251`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Practice range is 0 to 250 sessions.

<<20>>
```

</details>

### Step 125: `Harnessimp: set char viewer practice 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 126: `Harnessimp: set char viewer train 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Training session range is 0 to 50 sessions.

<<20>>
```

</details>

### Step 127: `Harnessimp: set char viewer train 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 128: `Harnessimp: set char viewer align 1001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Alignment range is -1000 to 1000.

<<20>>
```

</details>

### Step 129: `Harnessimp: set char viewer align -350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 130: `Harnessimp: set char viewer thirst 101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Thirst range is -1 to 100.

<<20>>
```

</details>

### Step 131: `Harnessimp: set char viewer thirst 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 132: `Harnessimp: set char viewer drunk 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 133: `Harnessimp: set char viewer full 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 134: `Harnessimp: set char viewer hunger -2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Full range is -1 to 100.

<<20>>
```

</details>

### Step 135: `Harnessimp: set char viewer hunger 40`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 136: `Harnessimp: set char viewer race bogus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That is not a valid race.

<<20>>
```

</details>

### Step 137: `Harnessimp: set char viewer race dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That is not a valid player race.

<<20>>
```

</details>

### Step 138: `Harnessimp: set char viewer race elf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 139: `Harnessimp: set char viewer group 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Only on NPCs.

<<20>>
```

</details>

### Step 140: `Harnessimp: set char viewer bogusfield 3`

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

### Step 141: `Harnessimp: set mob monster class mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Mobiles have no class.

<<20>>
```

</details>

### Step 142: `Harnessimp: set mob monster level 61`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level range is 0 to 60.

<<20>>
```

</details>

### Step 143: `Harnessimp: set mob monster level 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 144: `Harnessimp: set mob monster thirst 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 145: `Harnessimp: set mob monster group 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 146: `Harnessimp: set mob monster race dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 147: `Harnessimp: set mob monster sex 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 148: `Harnessimp: set mob monster hp 250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 149: `Harnessimp: stat char viewer`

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

### Step 150: `Harnessimp: stat mob monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: monster
Vnum: 3702  Format: new  Race: dragon  Group: 7  Sex: male  Room: 3700
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 8/250  Mana: 100/100  Move: 100/100  Practices: 0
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

### Step 151: `Viewer: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Viewer the Swordpupil, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: mage
You have 20/500 hit, 100/400 mana, 100/300 movement.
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

<<20>>
```

</details>

### Step 152: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 607, port 607.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 153: `Harnessimp: rngseed 1805`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1805.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 154: `Harnessimp: load obj 3032`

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

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 155: `Harnessimp: set obj`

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

### Step 156: `Harnessimp: set obj bag`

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

### Step 157: `Harnessimp: set obj nosuchthing v0 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nothing like that in heaven or earth.

<<20>>
```

</details>

### Step 158: `Harnessimp: set obj bag v0 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 159: `Harnessimp: set obj bag value1 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 160: `Harnessimp: set obj bag v2 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Harnessimp: set obj bag value3 4`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 162: `Harnessimp: set obj bag v4 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 163: `Harnessimp: set obj bag extra 64`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 164: `Harnessimp: set obj bag wear 16385`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 165: `Harnessimp: set obj bag level 9`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 166: `Harnessimp: set obj bag weight 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 167: `Harnessimp: set obj bag cost 77`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 168: `Harnessimp: set obj bag timer 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 169: `Harnessimp: set obj bag bogusfield 1`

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

### Step 170: `Harnessimp: stat obj bag`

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

### Step 171: `Harnessimp: set room`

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

### Step 172: `Harnessimp: set room 3700`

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

### Step 173: `Harnessimp: set room 99999 flags 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 174: `Harnessimp: set room 3700 flags abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Value must be numeric.

<<20>>
```

</details>

### Step 175: `Harnessimp: set room 3700 sector 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 176: `Harnessimp: set room 3700 flags 8`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 177: `Harnessimp: set room 3700 bogusfield 1`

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

### Step 178: `Harnessimp: stat room`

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

### Step 179: `Harnessimp: set skill`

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

### Step 180: `Harnessimp: set skill viewer`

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

### Step 181: `Harnessimp: set skill viewer dagger`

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

### Step 182: `Harnessimp: set skill nosuchone dagger 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 183: `Harnessimp: set skill monster dagger 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 184: `Harnessimp: set skill viewer nosuchskill 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such skill or spell.

<<20>>
```

</details>

### Step 185: `Harnessimp: set skill viewer dagger abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Value must be numeric.

<<20>>
```

</details>

### Step 186: `Harnessimp: set skill viewer dagger 101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Value range is 0 to 100.

<<20>>
```

</details>

### Step 187: `Harnessimp: set skill viewer dagger 75`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 188: `Harnessimp: set spell viewer all 40`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 189: `Viewer: skills`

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

### Step 190: `Viewer: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<23>>
```

</details>

### Step 191: `Harnessimp: set room 3700 flags 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 192: `Harnessimp: set room 3700 sector 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 193: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 448, port 448.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 194: `Harnessimp: rngseed 1806`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1806.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 195: `Harnessimp: string`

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

### Step 196: `Harnessimp: string char`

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

### Step 197: `Harnessimp: string char viewer`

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

### Step 198: `Harnessimp: string char viewer title`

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

### Step 199: `Harnessimp: string char nosuchone short A nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 200: `Harnessimp: string char viewer name Newname`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on PC's.

<<20>>
```

</details>

### Step 201: `Harnessimp: string char viewer title the Renamed`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 202: `Harnessimp: string char viewer short a strung viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 203: `Harnessimp: string char viewer long A strung viewer stands here.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 204: `Harnessimp: string char viewer description A viewer, strung by an imp.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 205: `Harnessimp: string char viewer spec spec_fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on PC's.

<<20>>
```

</details>

### Step 206: `Harnessimp: string mob monster name monster strung`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 207: `Harnessimp: string mob monster short the strung monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 208: `Harnessimp: string mob monster long The strung monster is here.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 209: `Harnessimp: string mob monster desc A strung monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 210: `Harnessimp: string mob monster title the Monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 211: `Harnessimp: string mob monster spec spec_nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such spec fun.

<<20>>
```

</details>

### Step 212: `Harnessimp: string mob monster spec spec_fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 213: `Harnessimp: string mob monster bogusfield x`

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

### Step 214: `Harnessimp: string obj nosuchthing short x`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nothing like that in heaven or earth.

<<20>>
```

</details>

### Step 215: `Harnessimp: string obj bag name bag strung`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 216: `Harnessimp: string obj bag short a strung bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 217: `Harnessimp: string obj bag long A strung bag lies here.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 218: `Harnessimp: string obj bag ed`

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

### Step 219: `Harnessimp: string obj bag extended strung A strung extra description.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Harnessimp: string obj bag bogusfield x`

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

### Step 221: `Harnessimp: string bogus viewer name x`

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

### Step 222: `Harnessimp: look`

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

### Step 223: `Harnessimp: look strung`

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

### Step 224: `Harnessimp: stat mob strung`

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

### Step 225: `Harnessimp: stat obj strung`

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

### Step 226: `Viewer: who`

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

### Step 227: `Viewer: look`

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

### Step 228: `Viewer: look monster`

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

### Step 229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 442, port 442.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 230: `Harnessimp: rngseed 1807`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1807.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 231: `Harnessimp: flag`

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

### Step 232: `Harnessimp: flag mob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
What do you wish to set flags on?

<<20>>
```

</details>

### Step 233: `Harnessimp: flag mob monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You need to specify a flag to set.

<<20>>
```

</details>

### Step 234: `Harnessimp: flag mob monster act`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Which flags do you wish to change?

<<20>>
```

</details>

### Step 235: `Harnessimp: flag obj bag extra glow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 236: `Harnessimp: flag mob nosuchone act sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find them.

<<20>>
```

</details>

### Step 237: `Harnessimp: flag mob monster bogus sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That's not an acceptable flag.

<<20>>
```

</details>

### Step 238: `Harnessimp: flag mob monster act +aggressive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Which flags do you wish to change?

<<20>>
```

</details>

### Step 239: `Harnessimp: flag mob monster act + aggressive`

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

### Step 240: `Harnessimp: flag mob monster act - aggressive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 241: `Harnessimp: flag mob monster act = sentinel scavenger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 242: `Harnessimp: flag mob monster act nosuchflag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That flag doesn't exist!

<<20>>
```

</details>

### Step 243: `Harnessimp: flag mob monster act scavenger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 244: `Harnessimp: flag mob monster aff + sanctuary`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 245: `Harnessimp: flag mob monster imm + fire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<31>>
```

</details>

#### Viewer

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<23>>
```

</details>

#### Nearby

Same on both (6 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches you.
Your slash misses the strung monster.
The strung monster is in awful condition.

<<17>>
```

</details>

### Step 246: `Harnessimp: flag mob monster res + cold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 247: `Harnessimp: flag mob monster vuln + light`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 248: `Harnessimp: flag mob monster form - edible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 249: `Harnessimp: flag mob monster parts + wings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 250: `Harnessimp: flag mob monster comm + quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Comm can't be set on NPCs.

<<20>>
```

</details>

### Step 251: `Harnessimp: flag mob monster plr + killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Use act for NPCs.

<<20>>
```

</details>

### Step 252: `Harnessimp: flag char viewer act + sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Use plr for PCs.

<<20>>
```

</details>

### Step 253: `Harnessimp: flag char viewer form + edible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Form can't be set on PCs.

<<20>>
```

</details>

### Step 254: `Harnessimp: flag char viewer parts + wings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Parts can't be set on PCs.

<<20>>
```

</details>

### Step 255: `Harnessimp: flag char viewer comm + quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 256: `Harnessimp: flag char viewer comm - quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 257: `Harnessimp: flag char viewer plr holylight`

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

Same on both (6 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches you.
The strung monster parries your attack.
The strung monster is in awful condition.

<<16>>
```

</details>

### Step 258: `Harnessimp: flag char viewer aff + flying`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Harnessimp: stat mob monster`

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
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: fighting  Wimpy: 0
Damage: 1d3  Message:  claw
Fighting: Nearby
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

### Step 260: `Harnessimp: stat char viewer`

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

### Step 261: `Harnessimp: flag char viewer aff + invisible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 262: `Harnessimp: look`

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
(White Aura) the strung monster is here, fighting Nearby.
Nearby is here, fighting the strung monster.
(White Aura) An acolyte of Zump welcomes you to mud school.
Lowgod the Supreme Master of War is here.

<<20>>
```

</details>

### Step 263: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 264: `Harnessimp: look`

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
(White Aura) the strung monster is here, fighting Nearby.
Nearby is here, fighting the strung monster.
(White Aura) An acolyte of Zump welcomes you to mud school.
(Invis) Viewer the Renamed is here.
Lowgod the Supreme Master of War is here.

<<20>>
```

</details>

### Step 265: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode off.

<<20>>
```

</details>

### Step 266: `Harnessimp: flag char viewer aff - invisible`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find them.

<<20>>
```

</details>

### Step 267: `Viewer: look`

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
(White Aura) the strung monster is here, fighting Nearby.
Nearby is here, fighting the strung monster.
(White Aura) An acolyte of Zump welcomes you to mud school.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<23>>
```

</details>

### Step 268: `Harnessimp: flag char viewer aff - flying`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find them.

<<20>>
```

</details>

### Step 269: `Harnessimp: flag char viewer plr holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You can't find them.
The strung monster's claw misses Nearby.
Nearby's slash misses the strung monster.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw misses Nearby.
Nearby's slash misses the strung monster.

<<31>>
```

</details>

#### Viewer

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw misses Nearby.
Nearby's slash misses the strung monster.

<<23>>
```

</details>

#### Nearby

Same on both (6 lines).

<details><summary>output</summary>

```text

The strung monster's claw misses you.
Your slash misses the strung monster.
The strung monster is in awful condition.

<<16>>
```

</details>

### Step 270: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1289, port 1289.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 271: `Harnessimp: rngseed 1808`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1808.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 272: `Harnessimp: echo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Local echo what?

<<20>>
```

</details>

### Step 273: `Harnessimp: echo A local echo.`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

A local echo.
The strung monster is in awful condition.

<<16>>
```

</details>

### Step 274: `Harnessimp: gecho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Global echo what?

<<20>>
```

</details>

### Step 275: `Harnessimp: gecho A global echo.`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

A global echo.
The strung monster is in awful condition.

<<16>>
```

</details>

### Step 276: `Harnessimp: zecho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Zone echo what?

<<20>>
```

</details>

### Step 277: `Harnessimp: zecho A zone echo.`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

A zone echo.
The strung monster is in awful condition.

<<16>>
```

</details>

### Step 278: `Harnessimp: pecho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Personal echo what?

<<20>>
```

</details>

### Step 279: `Harnessimp: pecho viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Personal echo what?

<<20>>
```

</details>

### Step 280: `Harnessimp: pecho nosuchone Hello.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Target not found.

<<20>>
```

</details>

### Step 281: `Harnessimp: pecho viewer A personal echo.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Target not found.
The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<31>>
```

</details>

#### Viewer

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<23>>
```

</details>

#### Nearby

Same on both (6 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches you.
Your slash scratches the strung monster.
The strung monster is in awful condition.

<<15>>
```

</details>

### Step 282: `Harnessimp: pecho lowgod A personal echo to a god.`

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

### Step 283: `Harnessimp: pecho monster An echo to a mob.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> An echo to a mob.

<<20>>
```

</details>

### Step 284: `Lowgod: echo A lower local echo.`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

A lower local echo.
The strung monster is in awful condition.

<<15>>
```

</details>

### Step 285: `Lowgod: gecho A lower global echo.`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

A lower global echo.
The strung monster is in awful condition.

<<15>>
```

</details>

### Step 286: `Lowgod: zecho A lower zone echo.`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

A lower zone echo.
The strung monster is in awful condition.

<<15>>
```

</details>

### Step 287: `Lowgod: pecho harnessimp A lower personal echo.`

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

### Step 288: `Lowgod: pecho viewer A lower echo to a mortal.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Target not found.

<<31>>
```

</details>

### Step 289: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 865, port 865.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 290: `Harnessimp: rngseed 1809`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1809.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 291: `Harnessimp: dump`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 292: `Harnessimp: guild`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: guild <char> <cln name>

<<20>>
```

</details>

### Step 293: `Harnessimp: guild viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Syntax: guild <char> <cln name>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<31>>
```

</details>

#### Viewer

Same on both (5 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<23>>
```

</details>

#### Nearby

Same on both (6 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches you.
Your slash misses the strung monster.
The strung monster is in awful condition.

<<14>>
```

</details>

### Step 294: `Harnessimp: guild nosuchone rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't playing.

<<20>>
```

</details>

### Step 295: `Harnessimp: guild viewer bogusclan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't playing.

<<20>>
```

</details>

### Step 296: `Harnessimp: guild viewer loner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't playing.

<<20>>
```

</details>

### Step 297: `Harnessimp: guild viewer none`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't playing.

<<20>>
```

</details>

### Step 298: `Harnessimp: guild monster loner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a loner.

<<20>>
```

</details>

### Step 299: `Harnessimp: guild viewer n`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't playing.

<<20>>
```

</details>

### Step 300: `Viewer: who`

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

### Step 301: `Harnessimp: penalty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread penalties.

<<20>>
```

</details>

### Step 302: `Harnessimp: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no penalties for you.

<<20>>
```

</details>

### Step 303: `Lowgod: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no penalties for you.

<<31>>
```

</details>

### Step 304: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1306, port 1306.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 305: `final drain`

Passes: stock 169, port 169 (ran 169).
The drain ended after 60 passes with no output.

#### Harnessimp

Same on both (41 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.

<<20>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<20>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<20>>
The strung monster's claw scratches Nearby.

<<20>>
The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<20>>
The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<20>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<20>>
The strung monster's claw scratches Nearby.
Nearby is stunned, but will probably recover.

<<20>>
The strung monster's claw grazes Nearby.
Nearby is mortally wounded, and will die soon, if not aided.
Nearby is mortally wounded, and will die soon, if not aided.

<<20>>
The strung monster's claw grazes Nearby.
Nearby is DEAD!!
You hear Nearby's death cry.

<<20>>
```

</details>

#### Lowgod

Same on both (41 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.

<<31>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<31>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<31>>
The strung monster's claw scratches Nearby.

<<31>>
The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<31>>
The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<31>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<31>>
The strung monster's claw scratches Nearby.
Nearby is stunned, but will probably recover.

<<31>>
The strung monster's claw grazes Nearby.
Nearby is mortally wounded, and will die soon, if not aided.
Nearby is mortally wounded, and will die soon, if not aided.

<<42>>
The strung monster's claw grazes Nearby.
Nearby is DEAD!!
You hear Nearby's death cry.

<<42>>
```

</details>

#### Viewer

Same on both (41 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches Nearby.

<<23>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<23>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<23>>
The strung monster's claw scratches Nearby.

<<23>>
The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<23>>
The strung monster's claw scratches Nearby.
Nearby's slash scratches the strung monster.

<<23>>
The strung monster's claw scratches Nearby.
Nearby's slash misses the strung monster.

<<23>>
The strung monster's claw scratches Nearby.
Nearby is stunned, but will probably recover.

<<23>>
The strung monster's claw grazes Nearby.
Nearby is mortally wounded, and will die soon, if not aided.
Nearby is mortally wounded, and will die soon, if not aided.

<<26>>
The strung monster's claw grazes Nearby.
Nearby is DEAD!!
You hear Nearby's death cry.

<<26>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

You hear someone's death cry.

<<20>>
```

</details>

#### Nearby

Same on both (49 lines).

<details><summary>output</summary>

```text

The strung monster's claw scratches you.
The strung monster parries your attack.
The strung monster is in awful condition.

<<13>>
The strung monster's claw scratches you.
Your slash misses the strung monster.
The strung monster is in awful condition.

<<12>>
The strung monster's claw scratches you.
Your slash misses the strung monster.
The strung monster is in awful condition.

<<10>>
The strung monster's claw scratches you.
The strung monster parries your attack.
The strung monster is in awful condition.

<<9>>
The strung monster's claw scratches you.
Your slash scratches the strung monster.
The strung monster is in awful condition.

<<7>>
The strung monster's claw scratches you.
Your slash scratches the strung monster.
The strung monster is in awful condition.

<<5>>
The strung monster's claw scratches you.
You sure are BLEEDING!
Your slash misses the strung monster.
The strung monster is in awful condition.

<<2>>
The strung monster's claw scratches you.
You are stunned, but will probably recover.

<<-1>>
You are mortally wounded, and will die soon, if not aided.
You are mortally wounded, and will die soon, if not aided.

<<-8>>
You have been KILLED!!


<<1>>
```

</details>

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Notes

- No hunk. load, clone (with recursive_clone, and obj_check at trust 55), purge, set with every mset, oset, rset and sset field and range, string, flag (every field and operator, including stock's `+word` parse), the four echoes with their trust prefixes, dump, guild and penalty all matched stock, with the RNG in step and no lagged step.
