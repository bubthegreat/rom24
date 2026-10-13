# Differential run: `socials`

| | |
|---|---|
| Scenario | `socials` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 10 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12 |
| Steps | 864, 976 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1210 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Socactor | 13 / 13 |  | telnet |
| 9 | Socactor: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Socvictim | 13 / 13 |  | telnet |
| 11 | Socvictim: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Socwatcher | 13 / 13 |  | telnet |
| 13 | Socwatcher: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 55 / 55 | same |
| 15 | Harnessimp: rngseed 1211 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Socactor: gack | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Socactor: gack self | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Socactor: gack socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Socactor: kiss | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Socactor: kiss self | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Socactor: kiss socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Socactor: bounce | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Socactor: bounce self | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Socactor: bounce socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Socactor: smile | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Socactor: smile self | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Socactor: smile socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Socactor: dance | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Socactor: dance self | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Socactor: dance socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Socactor: cackle | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Socactor: cackle self | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Socactor: cackle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Socactor: laugh | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Socactor: laugh self | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Socactor: laugh socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Socactor: giggle | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Socactor: giggle self | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Socactor: giggle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Socactor: shake | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Socactor: shake self | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Socactor: shake socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Socactor: puke | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Socactor: puke self | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Socactor: puke socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Socactor: growl | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Socactor: growl self | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Socactor: growl socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Socactor: scream | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Socactor: scream self | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Socactor: scream socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Socactor: comfort | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Socactor: comfort self | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Socactor: comfort socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Socactor: sigh | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Socactor: sigh self | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Socactor: sigh socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Socactor: sulk | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Socactor: sulk self | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Socactor: sulk socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Socactor: hug | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Socactor: hug self | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Socactor: hug socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Socactor: snuggle | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Socactor: snuggle self | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Socactor: snuggle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Socactor: cuddle | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Socactor: cuddle self | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Socactor: cuddle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Socactor: nuzzle | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Socactor: nuzzle self | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Socactor: nuzzle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Socactor: cry | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Socactor: cry self | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Socactor: cry socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 51 / 51 | same |
| 77 | Harnessimp: rngseed 1212 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Socactor: poke | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Socactor: poke self | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Socactor: poke socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Socactor: accuse | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Socactor: accuse self | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Socactor: accuse socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Socactor: grin | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Socactor: grin self | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Socactor: grin socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Socactor: bow | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Socactor: bow self | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Socactor: bow socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Socactor: applaud | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Socactor: applaud self | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Socactor: applaud socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Socactor: blush | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Socactor: blush self | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Socactor: blush socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Socactor: burp | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Socactor: burp self | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Socactor: burp socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Socactor: chuckle | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Socactor: chuckle self | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Socactor: chuckle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Socactor: clap | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Socactor: clap self | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Socactor: clap socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Socactor: cough | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Socactor: cough self | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Socactor: cough socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Socactor: curtsey | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Socactor: curtsey self | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Socactor: curtsey socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Socactor: fart | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Socactor: fart self | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Socactor: fart socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Socactor: flip | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Socactor: flip self | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Socactor: flip socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Socactor: fondle | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Socactor: fondle self | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Socactor: fondle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Socactor: frown | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Socactor: frown self | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Socactor: frown socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Socactor: gasp | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Socactor: gasp self | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Socactor: gasp socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Socactor: glare | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Socactor: glare self | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Socactor: glare socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Socactor: groan | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Socactor: groan self | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Socactor: groan socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Socactor: grope | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Socactor: grope self | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Socactor: grope socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Socactor: hiccup | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Socactor: hiccup self | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Socactor: hiccup socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 55 / 55 | same |
| 139 | Harnessimp: rngseed 1213 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Socactor: lick | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Socactor: lick self | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Socactor: lick socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Socactor: love | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Socactor: love self | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Socactor: love socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Socactor: moan | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Socactor: moan self | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Socactor: moan socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Socactor: nibble | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Socactor: nibble self | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Socactor: nibble socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Socactor: pout | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Socactor: pout self | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Socactor: pout socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Socactor: ruffle | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Socactor: ruffle self | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Socactor: ruffle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Socactor: shiver | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Socactor: shiver self | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Socactor: shiver socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Socactor: shrug | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Socactor: shrug self | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Socactor: shrug socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Socactor: sing | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Socactor: sing self | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Socactor: sing socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Socactor: slap | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Socactor: slap self | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Socactor: slap socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Socactor: smirk | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Socactor: smirk self | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Socactor: smirk socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Socactor: snap | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Socactor: snap self | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Socactor: snap socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Socactor: sneeze | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Socactor: sneeze self | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Socactor: sneeze socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Socactor: snicker | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Socactor: snicker self | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Socactor: snicker socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Socactor: sniff | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Socactor: sniff self | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Socactor: sniff socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Socactor: snore | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Socactor: snore self | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Socactor: snore socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Socactor: squeeze | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Socactor: squeeze self | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Socactor: squeeze socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Socactor: stare | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Socactor: stare self | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Socactor: stare socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Socactor: strut | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Socactor: strut self | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Socactor: strut socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Socactor: thank | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Socactor: thank self | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Socactor: thank socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 81 / 81 | same |
| 201 | Harnessimp: rngseed 1214 | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Socactor: twiddle | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Socactor: twiddle self | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Socactor: twiddle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Socactor: wave | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Socactor: wave self | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Socactor: wave socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Socactor: whistle | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Socactor: whistle self | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Socactor: whistle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Socactor: wiggle | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Socactor: wiggle self | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Socactor: wiggle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Socactor: wink | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Socactor: wink self | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Socactor: wink socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Socactor: yawn | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Socactor: yawn self | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Socactor: yawn socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Socactor: snowball | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Socactor: snowball self | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Socactor: snowball socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Socactor: french | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Socactor: french self | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Socactor: french socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Socactor: comb | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Socactor: comb self | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Socactor: comb socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Socactor: massage | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Socactor: massage self | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Socactor: massage socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Socactor: tickle | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Socactor: tickle self | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Socactor: tickle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Socactor: pat | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Socactor: pat self | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Socactor: pat socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Socactor: curse | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Socactor: curse self | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Socactor: curse socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Socactor: pray | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Socactor: pray self | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Socactor: pray socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Socactor: beg | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Socactor: beg self | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Socactor: beg socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Socactor: cringe | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Socactor: cringe self | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Socactor: cringe socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Socactor: daydream | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Socactor: daydream self | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Socactor: daydream socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Socactor: fume | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Socactor: fume self | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Socactor: fume socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Socactor: grovel | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Socactor: grovel self | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Socactor: grovel socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Socactor: hop | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Socactor: hop self | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Socactor: hop socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 69 / 69 | same |
| 263 | Harnessimp: rngseed 1215 | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Socactor: nudge | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Socactor: nudge self | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Socactor: nudge socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Socactor: ponder | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Socactor: ponder self | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Socactor: ponder socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Socactor: punch | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Socactor: punch self | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Socactor: punch socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Socactor: snarl | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Socactor: snarl self | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Socactor: snarl socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Socactor: spank | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Socactor: spank self | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Socactor: spank socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Socactor: hand | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Socactor: hand self | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Socactor: hand socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Socactor: yodel | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Socactor: yodel self | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Socactor: yodel socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Socactor: faint | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Socactor: faint self | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Socactor: faint socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Socactor: pinch | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Socactor: pinch self | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Socactor: pinch socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Socactor: stroke | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Socactor: stroke self | 1 (prompt) / 1 (prompt) |  | 6 allowed, timing |
| 293 | Socactor: stroke socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Socactor: apologize | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Socactor: apologize self | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Socactor: apologize socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Socactor: caress | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Socactor: caress self | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Socactor: caress socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Socactor: stagger | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Socactor: stagger self | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Socactor: stagger socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Socactor: snort | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Socactor: snort self | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Socactor: snort socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Socactor: slobber | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Socactor: slobber self | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Socactor: slobber socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Socactor: blink | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Socactor: blink self | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Socactor: blink socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Socactor: tease | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Socactor: tease self | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Socactor: tease socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Socactor: knee | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Socactor: knee self | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Socactor: knee socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Socactor: flirt | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Socactor: flirt self | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Socactor: flirt socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Socactor: tip | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Socactor: tip self | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Socactor: tip socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 70 / 70 | same |
| 325 | Harnessimp: rngseed 1216 | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Socactor: lust | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Socactor: lust self | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Socactor: lust socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Socactor: flutter | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Socactor: flutter self | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Socactor: flutter socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Socactor: bark | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Socactor: bark self | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Socactor: bark socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Socactor: howl | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Socactor: howl self | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Socactor: howl socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Socactor: babble | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Socactor: babble self | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Socactor: babble socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Socactor: ramble | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Socactor: ramble self | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Socactor: ramble socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Socactor: hush | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Socactor: hush self | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Socactor: hush socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Socactor: threaten | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Socactor: threaten self | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Socactor: threaten socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Socactor: roll | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Socactor: roll self | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Socactor: roll socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Socactor: swoon | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Socactor: swoon self | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Socactor: swoon socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Socactor: bird | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Socactor: bird self | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Socactor: bird socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Socactor: eyebrow | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Socactor: eyebrow self | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Socactor: eyebrow socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Socactor: serenade | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Socactor: serenade self | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Socactor: serenade socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Socactor: grimace | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Socactor: grimace self | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Socactor: grimace socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Socactor: boggle | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Socactor: boggle self | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Socactor: boggle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Socactor: beckon | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Socactor: beckon self | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Socactor: beckon socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Socactor: wonder | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Socactor: wonder self | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Socactor: wonder socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Socactor: worry | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Socactor: worry self | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Socactor: worry socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Socactor: drool | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Socactor: drool self | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Socactor: drool socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Socactor: nod | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Socactor: nod self | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Socactor: nod socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 66 / 66 | same |
| 387 | Harnessimp: rngseed 1217 | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Socactor: purr | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Socactor: purr self | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Socactor: purr socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Socactor: point | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Socactor: point self | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Socactor: point socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Socactor: rub | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Socactor: rub self | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Socactor: rub socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Socactor: bleed | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Socactor: bleed self | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Socactor: bleed socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Socactor: highfive | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Socactor: highfive self | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Socactor: highfive socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Socactor: propose | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Socactor: propose self | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Socactor: propose socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Socactor: peer | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Socactor: peer self | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Socactor: peer socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Socactor: worship | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Socactor: worship self | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Socactor: worship socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Socactor: bearhug | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Socactor: bearhug self | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Socactor: bearhug socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Socactor: innocent | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Socactor: innocent self | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Socactor: innocent socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Socactor: collapse | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Socactor: collapse self | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Socactor: collapse socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Socactor: stretch | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Socactor: stretch self | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Socactor: stretch socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Socactor: spam | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Socactor: spam self | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Socactor: spam socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Socactor: boast | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Socactor: boast self | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Socactor: boast socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Socactor: squirm | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Socactor: squirm self | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Socactor: squirm socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Socactor: moo | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Socactor: moo self | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Socactor: moo socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Socactor: moon | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Socactor: moon self | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Socactor: moon socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Socactor: goose | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Socactor: goose self | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Socactor: goose socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Socactor: wince | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Socactor: wince self | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Socactor: wince socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Socactor: type | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Socactor: type self | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Socactor: type socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 78 / 78 | same |
| 449 | Harnessimp: rngseed 1218 | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Socactor: brb | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Socactor: brb self | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Socactor: brb socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Socactor: mutter | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Socactor: mutter self | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Socactor: mutter socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Socactor: rofl | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Socactor: rofl self | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Socactor: rofl socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Socactor: sob | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Socactor: sob self | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Socactor: sob socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Socactor: pant | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Socactor: pant self | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Socactor: pant socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Socactor: whine | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Socactor: whine self | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Socactor: whine socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Socactor: flex | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Socactor: flex self | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Socactor: flex socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Socactor: embrace | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Socactor: embrace self | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Socactor: embrace socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Socactor: duck | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Socactor: duck self | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Socactor: duck socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Socactor: bonk | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Socactor: bonk self | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Socactor: bonk socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Socactor: squeal | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Socactor: squeal self | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Socactor: squeal socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Socactor: tackle | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Socactor: tackle self | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Socactor: tackle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Socactor: spit | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Socactor: spit self | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Socactor: spit socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Socactor: life | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Socactor: life self | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Socactor: life socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Socactor: mosh | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Socactor: mosh self | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Socactor: mosh socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Socactor: flinch | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Socactor: flinch self | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Socactor: flinch socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Socactor: air | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Socactor: air self | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Socactor: air socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Socactor: tweak | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Socactor: tweak self | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Socactor: tweak socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Socactor: peck | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Socactor: peck self | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Socactor: peck socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Socactor: explode | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Socactor: explode self | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Socactor: explode socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 72 / 72 | same |
| 511 | Harnessimp: rngseed 1219 | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Socactor: raspberry | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Socactor: raspberry self | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Socactor: raspberry socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Socactor: flash | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Socactor: flash self | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Socactor: flash socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Socactor: strip | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Socactor: strip self | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Socactor: strip socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Socactor: undress | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Socactor: undress self | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Socactor: undress socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Socactor: tongue | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Socactor: tongue self | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Socactor: tongue socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Socactor: view | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Socactor: view self | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Socactor: view socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Socactor: grumble | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Socactor: grumble self | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Socactor: grumble socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Socactor: cheer | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Socactor: cheer self | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Socactor: cheer socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Socactor: plead | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Socactor: plead self | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Socactor: plead socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Socactor: charge | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Socactor: charge self | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Socactor: charge socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Socactor: criticize | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Socactor: criticize self | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Socactor: criticize socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Socactor: run | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Socactor: run self | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Socactor: run socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Socactor: judge | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Socactor: judge self | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Socactor: judge socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Socactor: insane | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Socactor: insane self | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Socactor: insane socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Socactor: cover | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Socactor: cover self | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Socactor: cover socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Socactor: flare | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Socactor: flare self | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Socactor: flare socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Socactor: head | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Socactor: head self | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Socactor: head socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Socactor: pie | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Socactor: pie self | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Socactor: pie socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Socactor: cower | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Socactor: cower self | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Socactor: cower socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Socactor: noogie | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Socactor: noogie self | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Socactor: noogie socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 56 / 56 | same |
| 573 | Harnessimp: rngseed 1220 | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Socactor: yeehaw | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Socactor: yeehaw self | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Socactor: yeehaw socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Socactor: pissed | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Socactor: pissed self | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Socactor: pissed socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Socactor: passout | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Socactor: passout self | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Socactor: passout socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Socactor: adjust | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Socactor: adjust self | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Socactor: adjust socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Socactor: scratch | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Socactor: scratch self | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Socactor: scratch socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Socactor: meditate | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Socactor: meditate self | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Socactor: meditate socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Socactor: bkiss | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Socactor: bkiss self | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Socactor: bkiss socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Socactor: beer | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Socactor: beer self | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Socactor: beer socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Socactor: bcatch | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Socactor: bcatch self | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Socactor: bcatch socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Socactor: claw | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Socactor: claw self | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Socactor: claw socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Socactor: rose | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Socactor: rose self | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Socactor: rose socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Socactor: laces | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Socactor: laces self | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Socactor: laces socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Socactor: tag | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Socactor: tag self | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Socactor: tag socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Socactor: tank | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Socactor: tank self | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Socactor: tank socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Socactor: starve | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Socactor: starve self | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Socactor: starve socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Socactor: aargh | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Socactor: aargh self | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Socactor: aargh socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Socactor: homework | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Socactor: homework self | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Socactor: homework socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Socactor: puff | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Socactor: puff self | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Socactor: puff socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Socactor: yae | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Socactor: yae self | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Socactor: yae socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Socactor: lightbulb | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Socactor: lightbulb self | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Socactor: lightbulb socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 57 / 57 | same |
| 635 | Harnessimp: rngseed 1221 | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Socactor: voodoo | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Socactor: voodoo self | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Socactor: voodoo socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Socactor: ogg | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Socactor: ogg self | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Socactor: ogg socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Socactor: confused | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Socactor: confused self | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Socactor: confused socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Socactor: beam | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Socactor: beam self | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Socactor: beam socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Socactor: bite | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Socactor: bite self | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Socactor: bite socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Socactor: discodance | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Socactor: discodance self | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Socactor: discodance socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Socactor: scuff | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Socactor: scuff self | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Socactor: scuff socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Socactor: whap | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Socactor: whap self | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Socactor: whap socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Socactor: lag | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Socactor: lag self | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Socactor: lag socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Socactor: chortle | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Socactor: chortle self | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Socactor: chortle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Socactor: zerbert | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Socactor: zerbert self | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Socactor: zerbert socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Socactor: twitch | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Socactor: twitch self | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Socactor: twitch socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Socactor: leer | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Socactor: leer self | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Socactor: leer socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Socactor: polite | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Socactor: polite self | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Socactor: polite socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Socactor: mischievous | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Socactor: mischievous self | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Socactor: mischievous socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Socactor: accept | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Socactor: accept self | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Socactor: accept socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Socactor: anticipate | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Socactor: anticipate self | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Socactor: anticipate socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Socactor: shudder | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Socactor: shudder self | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Socactor: shudder socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Socactor: powertrip | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Socactor: powertrip self | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Socactor: powertrip socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Socactor: mull | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Socactor: mull self | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Socactor: mull socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 75 / 75 | same |
| 697 | Harnessimp: rngseed 1222 | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Socactor: wait | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Socactor: wait self | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Socactor: wait socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Socactor: bat | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Socactor: bat self | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Socactor: bat socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Socactor: sage | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Socactor: sage self | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Socactor: sage socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Socactor: contemplate | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Socactor: contemplate self | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Socactor: contemplate socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Socactor: agree | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Socactor: agree self | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Socactor: agree socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Socactor: toast | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Socactor: toast self | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Socactor: toast socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Socactor: conspire | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Socactor: conspire self | 1 (prompt) / 1 (prompt) |  | 4 allowed |
| 718 | Socactor: conspire socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Socactor: support | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Socactor: support self | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Socactor: support socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Socactor: pound | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Socactor: pound self | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Socactor: pound socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Socactor: wrist | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Socactor: wrist self | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Socactor: wrist socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Socactor: romeo | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Socactor: romeo self | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Socactor: romeo socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Socactor: camel | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Socactor: camel self | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Socactor: camel socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Socactor: whip | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Socactor: whip self | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Socactor: whip socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Socactor: cramp | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Socactor: cramp self | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Socactor: cramp socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Socactor: make | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Socactor: make self | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Socactor: make socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Socactor: sweep | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Socactor: sweep self | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Socactor: sweep socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Socactor: buff | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Socactor: buff self | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Socactor: buff socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Socactor: liver | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Socactor: liver self | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Socactor: liver socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Socactor: wrestle | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Socactor: wrestle self | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Socactor: wrestle socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Socactor: tie | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Socactor: tie self | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Socactor: tie socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 70 / 70 | same |
| 759 | Harnessimp: rngseed 1223 | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Socactor: tight | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Socactor: tight self | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Socactor: tight socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Socactor: fatality | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Socactor: fatality self | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Socactor: fatality socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Socactor: yowl | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Socactor: yowl self | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Socactor: yowl socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Socactor: silly | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Socactor: silly self | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Socactor: silly socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17 / 17 | same |
| 773 | Harnessimp: rngseed 1310 | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Socactor: smile nobodyhere | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Socactor: sm | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Socactor: gi | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Socactor: cac | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Socactor: sn | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Socactor: hu | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Socactor: gr | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Socvictim: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Socactor: poke socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Socwatcher: smile socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Socvictim: wake | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Socactor: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Socactor: smile | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Socactor: snore | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Socactor: snore socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Socactor: wake | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Socactor: rest | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Socactor: grin | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Socactor: stand | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: noemote socactor | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Socactor: smile | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Socactor: smile socvictim | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: noemote socactor | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Socactor: smile | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 41 / 41 | same |
| 799 | Harnessimp: rngseed 1410 | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 802 | Harnessimp: rngseed 1510 | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Socactor: gack monster | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 805 | Harnessimp: rngseed 1511 | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Socactor: kiss monster | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 808 | Harnessimp: rngseed 1512 | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Socactor: bounce monster | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 811 | Harnessimp: rngseed 1513 | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Socactor: smile monster | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 814 | Harnessimp: rngseed 1514 | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Socactor: dance monster | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 817 | Harnessimp: rngseed 1515 | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Socactor: cackle monster | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 820 | Harnessimp: rngseed 1516 | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Socactor: laugh monster | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 823 | Harnessimp: rngseed 1517 | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Socactor: giggle monster | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 826 | Harnessimp: rngseed 1518 | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Socactor: shake monster | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 829 | Harnessimp: rngseed 1519 | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Socactor: puke monster | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 832 | Harnessimp: rngseed 1520 | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Socactor: growl monster | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 835 | Harnessimp: rngseed 1521 | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Socactor: scream monster | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 838 | Harnessimp: rngseed 1522 | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Socactor: comfort monster | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 841 | Harnessimp: rngseed 1523 | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Socactor: sigh monster | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 844 | Harnessimp: rngseed 1524 | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Socactor: sulk monster | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17 / 17 | same |
| 847 | Harnessimp: rngseed 1525 | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Socactor: hug monster | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 850 | Harnessimp: rngseed 1526 | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Socactor: snuggle monster | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 853 | Harnessimp: rngseed 1527 | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Socactor: cuddle monster | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 856 | Harnessimp: rngseed 1528 | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Socactor: nuzzle monster | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 859 | Harnessimp: rngseed 1529 | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Socactor: cry monster | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19 / 19 | same |
| 862 | Harnessimp: purge monster | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19 / 19 | same |
| 864 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 1210`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1210.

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
RNG trace: 52369 draws in 13919 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 8: `login Socactor`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Socactor: stock WILL ECHO after 'Give me a password for Socactor: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Socactor: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor has entered the game.

<<20>>
```

</details>

#### Socactor

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Socactor (Y/N)? New character.
Give me a password for Socactor:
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

### Step 9: `Socactor: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Socvictim`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Socvictim: stock WILL ECHO after 'Give me a password for Socvictim: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Socvictim: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim has entered the game.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim has entered the game.

<<20>>
```

</details>

#### Socvictim

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Socvictim (Y/N)? New character.
Give me a password for Socvictim:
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
Socactor the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Socvictim: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socvictim

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Socwatcher`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Socwatcher: stock WILL ECHO after 'Give me a password for Socwatcher: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Socwatcher: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socwatcher has entered the game.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text

Socwatcher has entered the game.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socwatcher has entered the game.

<<20>>
```

</details>

#### Socwatcher

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Socwatcher (Y/N)? New character.
Give me a password for Socwatcher:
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
Socvictim the Swordpupil is here.
Socactor the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Socwatcher: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socwatcher

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `Harnessimp: rngstat`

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

### Step 15: `Harnessimp: rngseed 1211`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1211.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 16: `Socactor: gack`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor gacks with dismay!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Gaaack!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gacks with dismay!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gacks with dismay!

<<20>>
```

</details>

### Step 17: `Socactor: gack self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Appalled, Socactor gacks at himself!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
*GACK!*

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Appalled, Socactor gacks at himself!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Appalled, Socactor gacks at himself!

<<20>>
```

</details>

### Step 18: `Socactor: gack socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gacks expressively, shooting Socvictim a dismayed look.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Appalled, you gack at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gacks, and looks your way, dismayed.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gacks expressively, shooting Socvictim a dismayed look.

<<20>>
```

</details>

### Step 19: `Socactor: kiss`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Isn't there someone you want to kiss?

<<20>>
```

</details>

### Step 20: `Socactor: kiss self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
All the lonely people :(

<<20>>
```

</details>

### Step 21: `Socactor: kiss socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You kiss him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses Socvictim.

<<20>>
```

</details>

### Step 22: `Socactor: bounce`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces around with a happy smile.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
BOIINNNNNNGG!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces around with a happy smile.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces around with a happy smile.

<<20>>
```

</details>

### Step 23: `Socactor: bounce self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor plays basketball with his head.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bounce your head like a basketball.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor plays basketball with his head.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor plays basketball with his head.

<<20>>
```

</details>

### Step 24: `Socactor: bounce socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces onto Socvictim's lap and wiggles about.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bounce onto his lap and wiggle about.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces onto your lap and wiggles about.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces onto Socvictim's lap and wiggles about.

<<20>>
```

</details>

### Step 25: `Socactor: smile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smile happily.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

### Step 26: `Socactor: smile self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles at himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smile at yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles at himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles at himself.

<<20>>
```

</details>

### Step 27: `Socactor: smile socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams a smile at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smile at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams a smile at Socvictim.

<<20>>
```

</details>

### Step 28: `Socactor: dance`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dances wildly before you!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Feels silly, doesn't it?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dances wildly before you!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dances wildly before you!

<<20>>
```

</details>

### Step 29: `Socactor: dance self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor skips a light Fandango.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You skip and dance around by yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor skips a light Fandango.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor skips a light Fandango.

<<20>>
```

</details>

### Step 30: `Socactor: dance socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sends Socvictim across the dancefloor.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You lead him to the dancefloor.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sends you across the dancefloor.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sends Socvictim across the dancefloor.

<<20>>
```

</details>

### Step 31: `Socactor: cackle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and cackles with insane glee!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cackle gleefully.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and cackles with insane glee!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and cackles with insane glee!

<<20>>
```

</details>

### Step 32: `Socactor: cackle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is really crazy now!  he cackles at himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cackle at yourself.  Now, THAT'S strange!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is really crazy now!  he cackles at himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is really crazy now!  he cackles at himself.

<<20>>
```

</details>

### Step 33: `Socactor: cackle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cackles gleefully at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cackle gleefully at Socvictim

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cackles gleefully at you.  Better keep your distance from him.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cackles gleefully at Socvictim.

<<20>>
```

</details>

### Step 34: `Socactor: laugh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls down laughing.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fall down laughing.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls down laughing.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls down laughing.

<<20>>
```

</details>

### Step 35: `Socactor: laugh self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor laughs at himself.  Let's all join in!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You laugh at yourself.  I would, too.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor laughs at himself.  Let's all join in!!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor laughs at himself.  Let's all join in!!!

<<20>>
```

</details>

### Step 36: `Socactor: laugh socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor laughs at Socvictim mercilessly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You laugh at Socvictim mercilessly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor laughs at you mercilessly.  Hmmmmph.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor laughs at Socvictim mercilessly.

<<20>>
```

</details>

### Step 37: `Socactor: giggle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You giggle.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles.

<<20>>
```

</details>

### Step 38: `Socactor: giggle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles at himself.  he must be nervous or something.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You giggle at yourself, which makes you giggle at yourself, which makes you ...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles at himself.  he must be nervous or something.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles at himself.  he must be nervous or something.

<<20>>
```

</details>

### Step 39: `Socactor: giggle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles at Socvictim's actions.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You giggle in his presence.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles at you.  Hope it's not contagious!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor giggles at Socvictim's actions.

<<20>>
```

</details>

### Step 40: `Socactor: shake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes his head.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shake your head.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes his head.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes his head.

<<20>>
```

</details>

### Step 41: `Socactor: shake self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes and quivers like a bowl full of jelly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are shaken by yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes and quivers like a bowl full of jelly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes and quivers like a bowl full of jelly.

<<20>>
```

</details>

### Step 42: `Socactor: shake socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes Socvictim's hand.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shake his hand.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes your hand.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shakes Socvictim's hand.

<<20>>
```

</details>

### Step 43: `Socactor: puke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You puke...chunks everywhere!!! YUK!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes.

<<20>>
```

</details>

### Step 44: `Socactor: puke self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes on his clothes.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You puke on yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes on his clothes.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes on his clothes.

<<20>>
```

</details>

### Step 45: `Socactor: puke socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes on Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You puke on him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spews vomit and pukes all over your clothing!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pukes on Socvictim.

<<20>>
```

</details>

### Step 46: `Socactor: growl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Grrrrrrrrrr...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls.

<<20>>
```

</details>

### Step 47: `Socactor: growl self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls at himself.  This could get interesting...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You growl at yourself.  Boy, do you feel bitter!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls at himself.  This could get interesting...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls at himself.  This could get interesting...

<<20>>
```

</details>

### Step 48: `Socactor: growl socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls at Socvictim.  Better leave the room before the fighting starts.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Grrrrrrrrrr....take that, Socvictim!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls at you.  Hey, two can play it that way!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor growls at Socvictim.  Better leave the room before the fighting starts.

<<20>>
```

</details>

### Step 49: `Socactor: scream`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
ARRRRRRRRRRGH!!!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly!

<<20>>
```

</details>

### Step 50: `Socactor: scream self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly at himself!  Is there a full moon up?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You scream at yourself.  Yes, that's ONE way of relieving tension!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly at himself!  Is there a full moon up?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly at himself!  Is there a full moon up?

<<20>>
```

</details>

### Step 51: `Socactor: scream socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly at Socvictim.  Better leave before Socactor blames you, too!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
ARRRRRRRRRRGH!!!!!  Yes, it MUST have been his fault!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams at you!  That's not nice!  *sniff*

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly at Socvictim.  Better leave before Socactor blames you, too!!!

<<20>>
```

</details>

### Step 52: `Socactor: comfort`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Do you feel uncomfortable?

<<20>>
```

</details>

### Step 53: `Socactor: comfort self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor has no one to comfort him but himself

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You make a vain attempt to comfort yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor has no one to comfort him but himself

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor has no one to comfort him but himself

<<20>>
```

</details>

### Step 54: `Socactor: comfort socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor comforts Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You comfort him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor comforts you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor comforts Socvictim.

<<20>>
```

</details>

### Step 55: `Socactor: sigh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sigh.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs.

<<20>>
```

</details>

### Step 56: `Socactor: sigh self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs at himself.  What a sorry sight.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sigh at yourself.  You MUST be lonely.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs at himself.  What a sorry sight.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs at himself.  What a sorry sight.

<<20>>
```

</details>

### Step 57: `Socactor: sigh socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs at the sight of Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sigh as you think of him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs as he thinks of you.  Touching, huh?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs at the sight of Socvictim.

<<20>>
```

</details>

### Step 58: `Socactor: sulk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sulks in the corner.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sulk.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sulks in the corner.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sulks in the corner.

<<20>>
```

</details>

### Step 59: `Socactor: sulk self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 60: `Socactor: sulk socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 61: `Socactor: hug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Hug who?

<<20>>
```

</details>

### Step 62: `Socactor: hug self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself in a vain attempt to get friendship.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hug yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself in a vain attempt to get friendship.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself in a vain attempt to get friendship.

<<20>>
```

</details>

### Step 63: `Socactor: hug socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hug him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs Socvictim.

<<20>>
```

</details>

### Step 64: `Socactor: snuggle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who?

<<20>>
```

</details>

### Step 65: `Socactor: snuggle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snuggles up, getting ready to sleep.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snuggle up, getting ready to sleep.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snuggles up, getting ready to sleep.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snuggles up, getting ready to sleep.

<<20>>
```

</details>

### Step 66: `Socactor: snuggle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snuggles up to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snuggle him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snuggles up to you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snuggles up to Socvictim.

<<20>>
```

</details>

### Step 67: `Socactor: cuddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who do you feel like cuddling today?

<<20>>
```

</details>

### Step 68: `Socactor: cuddle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles up to his shadow.  What a sorry sight.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You must feel very cuddly indeed ... :)

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles up to his shadow.  What a sorry sight.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles up to his shadow.  What a sorry sight.

<<20>>
```

</details>

### Step 69: `Socactor: cuddle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cuddle him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles Socvictim.

<<20>>
```

</details>

### Step 70: `Socactor: nuzzle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Nuzzle who??

<<20>>
```

</details>

### Step 71: `Socactor: nuzzle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
I'm sorry, friend, but that's impossible.

<<20>>
```

</details>

### Step 72: `Socactor: nuzzle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor softly nuzzles Socvictim's neck.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nuzzle his neck softly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor softly nuzzles your neck.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor softly nuzzles Socvictim's neck.

<<20>>
```

</details>

### Step 73: `Socactor: cry`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bursts into tears.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Waaaaah..

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bursts into tears.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bursts into tears.

<<20>>
```

</details>

### Step 74: `Socactor: cry self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs quietly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cry to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs quietly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs quietly to himself.

<<20>>
```

</details>

### Step 75: `Socactor: cry socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cries on Socvictim's shoulder.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cry on his shoulder.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cries on your shoulder.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cries on Socvictim's shoulder.

<<20>>
```

</details>

### Step 76: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 51, port 51.
RNG trace: 69 draws in 69 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 77: `Harnessimp: rngseed 1212`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1212.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 78: `Socactor: poke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Poke who??

<<20>>
```

</details>

### Step 79: `Socactor: poke self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes himself in the ribs, looking very sheepish.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You poke yourself in the ribs, feeling very silly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes himself in the ribs, looking very sheepish.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes himself in the ribs, looking very sheepish.

<<20>>
```

</details>

### Step 80: `Socactor: poke socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes Socvictim in the ribs.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You poke him in the ribs.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes you in the ribs.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes Socvictim in the ribs.

<<20>>
```

</details>

### Step 81: `Socactor: accuse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is in an accusing mood.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Accuse who??

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is in an accusing mood.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is in an accusing mood.

<<20>>
```

</details>

### Step 82: `Socactor: accuse self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor seems to have a bad conscience.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You accuse yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor seems to have a bad conscience.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor seems to have a bad conscience.

<<20>>
```

</details>

### Step 83: `Socactor: accuse socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks accusingly at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look accusingly at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks accusingly at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks accusingly at Socvictim.

<<20>>
```

</details>

### Step 84: `Socactor: grin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin evilly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly.

<<20>>
```

</details>

### Step 85: `Socactor: grin self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins at himself.  You must wonder what's in his mind.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin at youself.  You must be getting very bad thoughts.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins at himself.  You must wonder what's in his mind.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins at himself.  You must wonder what's in his mind.

<<20>>
```

</details>

### Step 86: `Socactor: grin socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin evilly at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly at you.  Hmmm.  Better keep your distance.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly at Socvictim.

<<20>>
```

</details>

### Step 87: `Socactor: bow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bows deeply.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bow deeply.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bows deeply.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bows deeply.

<<20>>
```

</details>

### Step 88: `Socactor: bow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor folds up like a jacknife and kisses his own toes.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You kiss your toes.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor folds up like a jacknife and kisses his own toes.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor folds up like a jacknife and kisses his own toes.

<<20>>
```

</details>

### Step 89: `Socactor: bow socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bows before Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bow before him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bows before you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bows before Socvictim.

<<20>>
```

</details>

### Step 90: `Socactor: applaud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a round of applause.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Clap, clap, clap.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a round of applause.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a round of applause.

<<20>>
```

</details>

### Step 91: `Socactor: applaud self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor applauds at himself.  Boy, are we conceited!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You applaud at yourself.  Boy, are we conceited!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor applauds at himself.  Boy, are we conceited!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor applauds at himself.  Boy, are we conceited!

<<20>>
```

</details>

### Step 92: `Socactor: applaud socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at Socvictim's actions.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You clap at Socvictim's actions.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives you a round of applause.  You MUST'VE done something good!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at Socvictim's actions.

<<20>>
```

</details>

### Step 93: `Socactor: blush`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Your cheeks are burning.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes.

<<20>>
```

</details>

### Step 94: `Socactor: blush self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes as he notices his boo-boo.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You blush at your own folly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes as he notices his boo-boo.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes as he notices his boo-boo.

<<20>>
```

</details>

### Step 95: `Socactor: blush socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes as he sees Socvictim here.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You get all flustered up seeing him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes as he sees you here.  Such an effect on people!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blushes as he sees Socvictim here.

<<20>>
```

</details>

### Step 96: `Socactor: burp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps loudly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You burp loudly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps loudly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps loudly.

<<20>>
```

</details>

### Step 97: `Socactor: burp self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps at himself.  What a sick sight.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You burp at yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps at himself.  What a sick sight.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps at himself.  What a sick sight.

<<20>>
```

</details>

### Step 98: `Socactor: burp socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps loudly in response to Socvictim's remark.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You burp loudly to him in response.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps loudly in response to your remark.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burps loudly in response to Socvictim's remark.

<<20>>
```

</details>

### Step 99: `Socactor: chuckle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles politely.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You chuckle politely.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles politely.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles politely.

<<20>>
```

</details>

### Step 100: `Socactor: chuckle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at his own joke, since none of you would.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You chuckle at your own joke, since no one else would.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at his own joke, since none of you would.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at his own joke, since none of you would.

<<20>>
```

</details>

### Step 101: `Socactor: chuckle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at Socvictim's joke.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You chuckle at his joke.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at your joke.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at Socvictim's joke.

<<20>>
```

</details>

### Step 102: `Socactor: clap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shows his approval by clapping his hands together.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You clap your hands together.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shows his approval by clapping his hands together.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shows his approval by clapping his hands together.

<<20>>
```

</details>

### Step 103: `Socactor: clap self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at his own performance.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You clap at your own performance.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at his own performance.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at his own performance.

<<20>>
```

</details>

### Step 104: `Socactor: clap socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at Socvictim's performance.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You clap at his performance.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at your performance.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor claps at Socvictim's performance.

<<20>>
```

</details>

### Step 105: `Socactor: cough`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor coughs loudly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Yuck, try to cover your mouth next time!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor coughs loudly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor coughs loudly.

<<20>>
```

</details>

### Step 106: `Socactor: cough self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 107: `Socactor: cough socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 108: `Socactor: curtsey`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys gracefully.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You curtsey to your audience.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys gracefully.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys gracefully.

<<20>>
```

</details>

### Step 109: `Socactor: curtsey self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys to himself, since no one is paying attention to him.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You curtsey to your audience (yourself).

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys to himself, since no one is paying attention to him.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys to himself, since no one is paying attention to him.

<<20>>
```

</details>

### Step 110: `Socactor: curtsey socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys gracefully to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You curtsey to him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys gracefully for you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor curtseys gracefully to Socvictim.

<<20>>
```

</details>

### Step 111: `Socactor: fart`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lets off a real rip-roarer ... a greenish cloud envelops Socactor!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Where are your manners ?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lets off a real rip-roarer ... a greenish cloud envelops Socactor!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lets off a real rip-roarer ... a greenish cloud envelops Socactor!

<<20>>
```

</details>

### Step 112: `Socactor: fart self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor farts at himself.  Better him than you.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fart at yourself.  You deserve it.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor farts at himself.  Better him than you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor farts at himself.  Better him than you.

<<20>>
```

</details>

### Step 113: `Socactor: fart socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor farts in the direction of Socvictim.  Better flee before he turns to you!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fart at him.  Boy, you are sick.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor farts in your direction.  You gasp for air.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor farts in the direction of Socvictim.  Better flee before he turns to you!

<<20>>
```

</details>

### Step 114: `Socactor: flip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flips head over heels.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flip head over heels.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flips head over heels.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flips head over heels.

<<20>>
```

</details>

### Step 115: `Socactor: flip self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor does some nice tumbling and gymnastics.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tumble all over the room.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor does some nice tumbling and gymnastics.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor does some nice tumbling and gymnastics.

<<20>>
```

</details>

### Step 116: `Socactor: flip socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flips Socvictim over his shoulder.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flip him over your shoulder.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flips you over his shoulder.  Hmmmm.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flips Socvictim over his shoulder.

<<20>>
```

</details>

### Step 117: `Socactor: fondle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who needs to be fondled ?

<<20>>
```

</details>

### Step 118: `Socactor: fondle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fondly fondles himself - this is going too far!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fondly fondle yourself, feels funny doesn't it?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fondly fondles himself - this is going too far!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fondly fondles himself - this is going too far!!

<<20>>
```

</details>

### Step 119: `Socactor: fondle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fondly fondles Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fondly fondle him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fondly fondles you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fondly fondles Socvictim.

<<20>>
```

</details>

### Step 120: `Socactor: frown`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You frown disapprovingly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns.

<<20>>
```

</details>

### Step 121: `Socactor: frown self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns at himself.  What a sad puppy....

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You frown at yourself.  Poor baby.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns at himself.  What a sad puppy....

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns at himself.  What a sad puppy....

<<20>>
```

</details>

### Step 122: `Socactor: frown socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns at what Socvictim did.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You frown at what he did.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns at what you did.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor frowns at what Socvictim did.

<<20>>
```

</details>

### Step 123: `Socactor: gasp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps in astonishment.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You gasp in astonishment.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps in astonishment.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps in astonishment.

<<20>>
```

</details>

### Step 124: `Socactor: gasp self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor takes one look at himself and gasps in astonisment!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at yourself and gasp!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor takes one look at himself and gasps in astonisment!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor takes one look at himself and gasps in astonisment!

<<20>>
```

</details>

### Step 125: `Socactor: gasp socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps as he realizes what Socvictim did.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You gasp as you realize what he did.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps as he realizes what you did.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps as he realizes what Socvictim did.

<<20>>
```

</details>

### Step 126: `Socactor: glare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares around him.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You glare at nothing in particular.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares around him.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares around him.

<<20>>
```

</details>

### Step 127: `Socactor: glare self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at his feet, what is bothering him?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You glare icily at your feet, they are suddenly very cold.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at his feet, what is bothering him?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at his feet, what is bothering him?

<<20>>
```

</details>

### Step 128: `Socactor: glare socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You glare icily at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares icily at you, you feel cold to your bones.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at Socvictim.

<<20>>
```

</details>

### Step 129: `Socactor: groan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans loudly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You groan loudly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans loudly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans loudly.

<<20>>
```

</details>

### Step 130: `Socactor: groan self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans as he realizes what he has done.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You groan as you realize what you have done.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans as he realizes what he has done.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans as he realizes what he has done.

<<20>>
```

</details>

### Step 131: `Socactor: groan socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans at the sight of Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You groan at the sight of him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans at the sight of you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor groans at the sight of Socvictim.

<<20>>
```

</details>

### Step 132: `Socactor: grope`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Whom do you wish to grope ??

<<20>>
```

</details>

### Step 133: `Socactor: grope self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gropes himself - YUCK.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grope yourself - YUCK.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gropes himself - YUCK.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gropes himself - YUCK.

<<20>>
```

</details>

### Step 134: `Socactor: grope socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gropes Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Well, what sort of noise do you expect here?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gropes you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gropes Socvictim.

<<20>>
```

</details>

### Step 135: `Socactor: hiccup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hiccups.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
*HIC*

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hiccups.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hiccups.

<<20>>
```

</details>

### Step 136: `Socactor: hiccup self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 137: `Socactor: hiccup socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 138: `Harnessimp: rngstat`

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

### Step 139: `Harnessimp: rngseed 1213`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1213.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 140: `Socactor: lick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor licks his mouth and smiles.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You lick your mouth and smile.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks his mouth and smiles.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks his mouth and smiles.

<<20>>
```

</details>

### Step 141: `Socactor: lick self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks his own eyebrows.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You lick your own eyebrows.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks his own eyebrows.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks his own eyebrows.

<<20>>
```

</details>

### Step 142: `Socactor: lick socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks Socvictim's jawline delicately.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You lick Socvictim's jawline delicately.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks your jawline delicately.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor licks Socvictim's jawline delicately.

<<20>>
```

</details>

### Step 143: `Socactor: love`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor loves everybody in the world.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You love the whole world.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor loves everybody in the world.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor loves everybody in the world.

<<20>>
```

</details>

### Step 144: `Socactor: love self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor loves himself, can you believe it ?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Well, we already know you love yourself (lucky someone does !)

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor loves himself, can you believe it ?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor loves himself, can you believe it ?

<<20>>
```

</details>

### Step 145: `Socactor: love socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whispers softly to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell your true feelings to Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whispers to you sweet words of love.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whispers softly to Socvictim.

<<20>>
```

</details>

### Step 146: `Socactor: moan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts moaning.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You start to moan.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts moaning.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts moaning.

<<20>>
```

</details>

### Step 147: `Socactor: moan self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes himself moan.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You moan at yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes himself moan.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes himself moan.

<<20>>
```

</details>

### Step 148: `Socactor: moan socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor moans for the loss of Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You moan for the loss of him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor moans at the sight of you.  Hmmmm.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor moans for the loss of Socvictim.

<<20>>
```

</details>

### Step 149: `Socactor: nibble`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Nibble on who ?

<<20>>
```

</details>

### Step 150: `Socactor: nibble self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nibbles on his OWN ear (I wonder how it is done !!).

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nibble on your OWN ear ???????????????????

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nibbles on his OWN ear (I wonder how it is done !!).

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nibbles on his OWN ear (I wonder how it is done !!).

<<20>>
```

</details>

### Step 151: `Socactor: nibble socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nibbles on Socvictim's ear.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nibble on Socvictim's ear.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nibbles on your ear.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nibbles on Socvictim's ear.

<<20>>
```

</details>

### Step 152: `Socactor: pout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pouts.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Ah, don't take it so hard.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pouts.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pouts.

<<20>>
```

</details>

### Step 153: `Socactor: pout self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 154: `Socactor: pout socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 155: `Socactor: ruffle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You've got to ruffle SOMEONE.

<<20>>
```

</details>

### Step 156: `Socactor: ruffle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ruffles his hair - weirdo!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You ruffle your hair, wondering how far you can go before the rest think you're crazy.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ruffles his hair - weirdo!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ruffles his hair - weirdo!

<<20>>
```

</details>

### Step 157: `Socactor: ruffle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ruffles Socvictim's hair playfully.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You ruffle Socvictim's hair playfully.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ruffles your hair playfully.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ruffles Socvictim's hair playfully.

<<20>>
```

</details>

### Step 158: `Socactor: shiver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shivers uncomfortably.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Brrrrrrrrr.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shivers uncomfortably.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shivers uncomfortably.

<<20>>
```

</details>

### Step 159: `Socactor: shiver self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scares himself to shivers.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shiver to yourself?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scares himself to shivers.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scares himself to shivers.

<<20>>
```

</details>

### Step 160: `Socactor: shiver socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shivers at the thought of fighting Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shiver at the thought of fighting him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shivers at the suicidal thought of fighting you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shivers at the thought of fighting Socvictim.

<<20>>
```

</details>

### Step 161: `Socactor: shrug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs helplessly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shrug.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs helplessly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs helplessly.

<<20>>
```

</details>

### Step 162: `Socactor: shrug self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs to himself.  What a strange person.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shrug to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs to himself.  What a strange person.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs to himself.  What a strange person.

<<20>>
```

</details>

### Step 163: `Socactor: shrug socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs in response to Socvictim's question.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shrug in response to his question.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs in response to your question.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shrugs in response to Socvictim's question.

<<20>>
```

</details>

### Step 164: `Socactor: sing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

HEY CLERICS! I COULD USE A HEAL!  Socactor has begun to sing.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise your clear (?) voice towards the sky.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

HEY CLERICS! I COULD USE A HEAL!  Socactor has begun to sing.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

HEY CLERICS! I COULD USE A HEAL!  Socactor has begun to sing.

<<20>>
```

</details>

### Step 165: `Socactor: sing self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sings a little ditty to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sing a little ditty to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sings a little ditty to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sings a little ditty to himself.

<<20>>
```

</details>

### Step 166: `Socactor: sing socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sings a ballad to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sing a ballad to him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sings a ballad to you!  How sweet!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sings a ballad to Socvictim.

<<20>>
```

</details>

### Step 167: `Socactor: slap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
What is the sound of one hand slapping?

<<20>>
```

</details>

### Step 168: `Socactor: slap self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps himself, really strange ...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You slap yourself, silly you.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps himself, really strange ...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps himself, really strange ...

<<20>>
```

</details>

### Step 169: `Socactor: slap socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

*thwock!* Socactor slaps Socvictim!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
*thwock!* You slap Socvictim ringingly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps you stingingly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

*thwock!* Socactor slaps Socvictim!

<<20>>
```

</details>

### Step 170: `Socactor: smirk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smirk.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks.

<<20>>
```

</details>

### Step 171: `Socactor: smirk self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks at his own 'wisdom'.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smirk at yourself.  Okay.....

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks at his own 'wisdom'.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks at his own 'wisdom'.

<<20>>
```

</details>

### Step 172: `Socactor: smirk socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks at Socvictim's saying.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smirk at his saying.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks at your saying.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smirks at Socvictim's saying.

<<20>>
```

</details>

### Step 173: `Socactor: snap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps his fingers.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Eureka!  You snap your fingers.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps his fingers.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps his fingers.

<<20>>
```

</details>

### Step 174: `Socactor: snap self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps himself to attention.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snap yourself to attention.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps himself to attention.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps himself to attention.

<<20>>
```

</details>

### Step 175: `Socactor: snap socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps back at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snap back at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps back at you!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snaps back at Socvictim.

<<20>>
```

</details>

### Step 176: `Socactor: sneeze`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sneezes.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Gesundheit !

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sneezes.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sneezes.

<<20>>
```

</details>

### Step 177: `Socactor: sneeze self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 178: `Socactor: sneeze socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 179: `Socactor: snicker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers softly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snicker softly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers softly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers softly.

<<20>>
```

</details>

### Step 180: `Socactor: snicker self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers at his own evil thoughts.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snicker at your own evil thoughts.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers at his own evil thoughts.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers at his own evil thoughts.

<<20>>
```

</details>

### Step 181: `Socactor: snicker socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers with Socvictim about their shared secret.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snicker with him about your shared secret.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers with you about your shared secret.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snickers with Socvictim about their shared secret.

<<20>>
```

</details>

### Step 182: `Socactor: sniff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sniff sadly. *SNIFF*

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly.

<<20>>
```

</details>

### Step 183: `Socactor: sniff self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly at himself.  Something MUST be bothering him.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sniff sadly at your lost opportunities.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly at himself.  Something MUST be bothering him.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly at himself.  Something MUST be bothering him.

<<20>>
```

</details>

### Step 184: `Socactor: sniff socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly at the way Socvictim is treating him.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sniff sadly at the way he is treating you.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly at the way you are treating him.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sniffs sadly at the way Socvictim is treating him.

<<20>>
```

</details>

### Step 185: `Socactor: snore`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snores loudly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Zzzzzzzzzzzzzzzzz.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snores loudly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snores loudly.

<<20>>
```

</details>

### Step 186: `Socactor: snore self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 187: `Socactor: snore socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 188: `Socactor: squeeze`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Where, what, how, WHO ???

<<20>>
```

</details>

### Step 189: `Socactor: squeeze self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeezes himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You squeeze yourself - try to relax a little!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeezes himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeezes himself.

<<20>>
```

</details>

### Step 190: `Socactor: squeeze socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeezes Socvictim fondly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You squeeze him fondly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeezes you fondly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeezes Socvictim fondly.

<<20>>
```

</details>

### Step 191: `Socactor: stare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares at the sky.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stare at the sky.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares at the sky.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares at the sky.

<<20>>
```

</details>

### Step 192: `Socactor: stare self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares dreamily at himself - NARCISSIST!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stare dreamily at yourself - enough narcissism for now.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares dreamily at himself - NARCISSIST!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares dreamily at himself - NARCISSIST!

<<20>>
```

</details>

### Step 193: `Socactor: stare socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares dreamily at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stare dreamily at Socvictim, completely lost in his eyes..

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares dreamily at you, completely lost in your eyes.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares dreamily at Socvictim.

<<20>>
```

</details>

### Step 194: `Socactor: strut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts proudly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Strut your stuff.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts proudly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts proudly.

<<20>>
```

</details>

### Step 195: `Socactor: strut self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts to himself, lost in his own world.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You strut to yourself, lost in your own world.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts to himself, lost in his own world.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts to himself, lost in his own world.

<<20>>
```

</details>

### Step 196: `Socactor: strut socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts, hoping to get Socvictim's attention.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You strut to get his attention.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts, hoping to get your attention.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor struts, hoping to get Socvictim's attention.

<<20>>
```

</details>

### Step 197: `Socactor: thank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Thank you too.

<<20>>
```

</details>

### Step 198: `Socactor: thank self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor thanks himself since you won't.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You thank yourself since nobody else wants to !

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor thanks himself since you won't.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor thanks himself since you won't.

<<20>>
```

</details>

### Step 199: `Socactor: thank socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor thanks Socvictim heartily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You thank Socvictim heartily.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor thanks you heartily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor thanks Socvictim heartily.

<<20>>
```

</details>

### Step 200: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 81, port 81.
RNG trace: 81 draws in 79 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 201: `Harnessimp: rngseed 1214`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1214.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 202: `Socactor: twiddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor patiently twiddles his thumbs.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You patiently twiddle your thumbs.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor patiently twiddles his thumbs.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor patiently twiddles his thumbs.

<<20>>
```

</details>

### Step 203: `Socactor: twiddle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twiddles his own ears like Dumbo.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You twiddle your ears like Dumbo.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twiddles his own ears like Dumbo.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twiddles his own ears like Dumbo.

<<20>>
```

</details>

### Step 204: `Socactor: twiddle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twiddles Socvictim's ears.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You twiddle his ears.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twiddles your ears.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twiddles Socvictim's ears.

<<20>>
```

</details>

### Step 205: `Socactor: wave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves happily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wave.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves happily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves happily.

<<20>>
```

</details>

### Step 206: `Socactor: wave self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves goodbye to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Are you going on adventures as well??

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves goodbye to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves goodbye to himself.

<<20>>
```

</details>

### Step 207: `Socactor: wave socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves goodbye to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wave goodbye to Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves goodbye to you.  Have a good journey.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waves goodbye to Socvictim.

<<20>>
```

</details>

### Step 208: `Socactor: whistle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles appreciatively.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whistle appreciatively.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles appreciatively.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles appreciatively.

<<20>>
```

</details>

### Step 209: `Socactor: whistle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles a little tune to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whistle a little tune to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles a little tune to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles a little tune to himself.

<<20>>
```

</details>

### Step 210: `Socactor: whistle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles at the sight of Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whistle at the sight of him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles at the sight of you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whistles at the sight of Socvictim.

<<20>>
```

</details>

### Step 211: `Socactor: wiggle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles his bottom.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Your wiggle your bottom.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles his bottom.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles his bottom.

<<20>>
```

</details>

### Step 212: `Socactor: wiggle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles about like a fish.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wiggle about like a fish.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles about like a fish.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles about like a fish.

<<20>>
```

</details>

### Step 213: `Socactor: wiggle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles his bottom toward Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wiggle your bottom toward him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles his bottom toward you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wiggles his bottom toward Socvictim.

<<20>>
```

</details>

### Step 214: `Socactor: wink`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks suggestively.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Have you got something in your eye?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks suggestively.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks suggestively.

<<20>>
```

</details>

### Step 215: `Socactor: wink self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks at himself - something strange is going on...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wink at yourself ?? - what are you up to?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks at himself - something strange is going on...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks at himself - something strange is going on...

<<20>>
```

</details>

### Step 216: `Socactor: wink socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wink suggestively at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks suggestively at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks at Socvictim.

<<20>>
```

</details>

### Step 217: `Socactor: yawn`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yawns.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You must be tired.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yawns.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yawns.

<<20>>
```

</details>

### Step 218: `Socactor: yawn self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 219: `Socactor: yawn socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Socactor: snowball`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who do you want to throw a snowball at?

<<20>>
```

</details>

### Step 221: `Socactor: snowball self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor conjures a snowball out of the thin air and throws it at himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You conjure a snowball from the thin air and throw it at yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor conjures a snowball out of the thin air and throws it at himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor conjures a snowball out of the thin air and throws it at himself.

<<20>>
```

</details>

### Step 222: `Socactor: snowball socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor conjures a snowball from the thin air and throws it at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You throw a snowball in Socvictim's face.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor conjures a snowball from the thin air and throws it at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor conjures a snowball from the thin air and throws it at Socvictim.

<<20>>
```

</details>

### Step 223: `Socactor: french`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Kiss whom?

<<20>>
```

</details>

### Step 224: `Socactor: french self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes an attempt at kissing himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You gather yourself in your arms and try to kiss yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes an attempt at kissing himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes an attempt at kissing himself.

<<20>>
```

</details>

### Step 225: `Socactor: french socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses Socvictim passionately.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You give Socvictim a long and passionate kiss, it seems to last forever...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives you a long and passionate kiss, it seems to last forever...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses Socvictim passionately.

<<20>>
```

</details>

### Step 226: `Socactor: comb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Long inventory selected.

<<20>>
```

</details>

### Step 227: `Socactor: comb self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Combined inventory selected.

<<20>>
```

</details>

### Step 228: `Socactor: comb socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Long inventory selected.

<<20>>
```

</details>

### Step 229: `Socactor: massage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Massage what?  Thin air?

<<20>>
```

</details>

### Step 230: `Socactor: massage self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a show on yoga-positions, trying to massage himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You practice yoga as you try to massage yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a show on yoga-positions, trying to massage himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a show on yoga-positions, trying to massage himself.

<<20>>
```

</details>

### Step 231: `Socactor: massage socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor massages Socvictim's shoulders.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You gently massage Socvictim's shoulders.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gently massages your shoulders - Ahhhhhhhhhh...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor massages Socvictim's shoulders.

<<20>>
```

</details>

### Step 232: `Socactor: tickle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Whom do you want to tickle?

<<20>>
```

</details>

### Step 233: `Socactor: tickle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tickles himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tickle yourself, how funny!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tickles himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tickles himself.

<<20>>
```

</details>

### Step 234: `Socactor: tickle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tickles Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tickle Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tickles you - ho ho ho.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tickles Socvictim.

<<20>>
```

</details>

### Step 235: `Socactor: pat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Pat who?

<<20>>
```

</details>

### Step 236: `Socactor: pat self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pats himself on the head.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pat yourself on your head, very reassuring.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pats himself on the head.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pats himself on the head.

<<20>>
```

</details>

### Step 237: `Socactor: pat socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pats Socvictim on his head.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pat Socvictim on his head.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pats you on your head.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pats Socvictim on his head.

<<20>>
```

</details>

### Step 238: `Socactor: curse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swears : #@*"*&^*#%@*&! !!!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You swear loudly for a long time.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swears : #@*"*&^*#%@*&! !!!!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swears : #@*"*&^*#%@*&! !!!!!

<<20>>
```

</details>

### Step 239: `Socactor: curse self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts swearing at himself.  Why don't you help?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You swear at your own mistakes.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts swearing at himself.  Why don't you help?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts swearing at himself.  Why don't you help?

<<20>>
```

</details>

### Step 240: `Socactor: curse socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swears at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You swear at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swears at you!  Where are the manners?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swears at Socvictim.

<<20>>
```

</details>

### Step 241: `Socactor: pray`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs and grovels to the powers that be.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel righteous, and maybe a little foolish.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs and grovels to the powers that be.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs and grovels to the powers that be.

<<20>>
```

</details>

### Step 242: `Socactor: pray self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor performs some strange yoga-exercises and mumbles a prayer to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Talk about narcissism...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor performs some strange yoga-exercises and mumbles a prayer to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor performs some strange yoga-exercises and mumbles a prayer to himself.

<<20>>
```

</details>

### Step 243: `Socactor: pray socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls down and grovels in the dirt before Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You crawl in the dust before him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses the dirt at your feet.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls down and grovels in the dirt before Socvictim.

<<20>>
```

</details>

### Step 244: `Socactor: beg`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The gods fall down laughing at Socactor's request for mercy.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You beg the gods for mercy.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

The gods fall down laughing at Socactor's request for mercy.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

The gods fall down laughing at Socactor's request for mercy.

<<20>>
```

</details>

### Step 245: `Socactor: beg self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Begging yourself for money doesn't help.

<<20>>
```

</details>

### Step 246: `Socactor: beg socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs you for money. You graciously let him peep at your fortune.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You desperately try to squeeze a few coins from him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs Socvictim for a dime or two - or twenty !

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs you for money. You graciously let him peep at your fortune.

<<20>>
```

</details>

### Step 247: `Socactor: cringe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cringes in terror!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cringe in terror.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cringes in terror!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cringes in terror!

<<20>>
```

</details>

### Step 248: `Socactor: cringe self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
I beg your pardon?

<<20>>
```

</details>

### Step 249: `Socactor: cringe socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cringes away from Socvictim in mortal terror.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cringe away from him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cringes away from you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cringes away from Socvictim in mortal terror.

<<20>>
```

</details>

### Step 250: `Socactor: daydream`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks absent-minded, his eyes staring into space.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You dream of better times.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks absent-minded, his eyes staring into space.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks absent-minded, his eyes staring into space.

<<20>>
```

</details>

### Step 251: `Socactor: daydream self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 252: `Socactor: daydream socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 253: `Socactor: fume`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grits his teeth and fumes with rage.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Take it easy now! count to ten, very slowly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grits his teeth and fumes with rage.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grits his teeth and fumes with rage.

<<20>>
```

</details>

### Step 254: `Socactor: fume self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clenches his fists and stomps his feet, fuming with anger.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
That's right - hate yourself!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clenches his fists and stomps his feet, fuming with anger.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clenches his fists and stomps his feet, fuming with anger.

<<20>>
```

</details>

### Step 255: `Socactor: fume socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares at Socvictim, fuming with rage.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stare at him, fuming.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares at you, fuming with rage!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stares at Socvictim, fuming with rage.

<<20>>
```

</details>

### Step 256: `Socactor: grovel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grovels in the dirt.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grovel in the dirt.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grovels in the dirt.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grovels in the dirt.

<<20>>
```

</details>

### Step 257: `Socactor: grovel self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
That seems a little silly to me.

<<20>>
```

</details>

### Step 258: `Socactor: grovel socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grovels in the dirt before Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grovel before him

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grovels in the dirt before you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grovels in the dirt before Socvictim.

<<20>>
```

</details>

### Step 259: `Socactor: hop`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hops around like a little kid.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hop around like a little kid.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hops around like a little kid.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hops around like a little kid.

<<20>>
```

</details>

### Step 260: `Socactor: hop self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 261: `Socactor: hop socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 69, port 69.
RNG trace: 69 draws in 69 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 263: `Harnessimp: rngseed 1215`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1215.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 264: `Socactor: nudge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Nudge whom?

<<20>>
```

</details>

### Step 265: `Socactor: nudge self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nudges himself, to keep himself awake.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nudge yourself, for some strange reason.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nudges himself, to keep himself awake.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nudges himself, to keep himself awake.

<<20>>
```

</details>

### Step 266: `Socactor: nudge socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nudges Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nudge him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nudges you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nudges Socvictim.

<<20>>
```

</details>

### Step 267: `Socactor: ponder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sits down and thinks deeply.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You ponder the question.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sits down and thinks deeply.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sits down and thinks deeply.

<<20>>
```

</details>

### Step 268: `Socactor: ponder self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 269: `Socactor: ponder socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 270: `Socactor: punch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Punch whom?

<<20>>
```

</details>

### Step 271: `Socactor: punch self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor punches himself.  Why don't you join in?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You punch yourself.  You deserve it.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor punches himself.  Why don't you join in?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor punches himself.  Why don't you join in?

<<20>>
```

</details>

### Step 272: `Socactor: punch socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor punches Socvictim playfully.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You punch him playfully.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor punches you playfully.  OUCH!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor punches Socvictim playfully.

<<20>>
```

</details>

### Step 273: `Socactor: snarl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls angrily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grizzle your teeth and look mean.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls angrily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls angrily.

<<20>>
```

</details>

### Step 274: `Socactor: snarl self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls at himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snarl at yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls at himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls at himself.

<<20>>
```

</details>

### Step 275: `Socactor: snarl socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snarl at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls at you, for some reason.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snarls at Socvictim.

<<20>>
```

</details>

### Step 276: `Socactor: spank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Spank whom?

<<20>>
```

</details>

### Step 277: `Socactor: spank self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spanks himself....HMMMMMMM...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You spank yourself....HMMMMMMM...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spanks himself....HMMMMMMM...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spanks himself....HMMMMMMM...

<<20>>
```

</details>

### Step 278: `Socactor: spank socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spanks Socvictim playfully.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You spank him playfully.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spanks you playfully.  OUCH!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spanks Socvictim playfully.

<<20>>
```

</details>

### Step 279: `Socactor: hand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Kiss whose hand?

<<20>>
```

</details>

### Step 280: `Socactor: hand self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses his own hand.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You kiss your own hand.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses his own hand.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses his own hand.

<<20>>
```

</details>

### Step 281: `Socactor: hand socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses Socvictim's hand.  How continental!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You kiss his hand.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses your hand.  How continental!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kisses Socvictim's hand.  How continental!

<<20>>
```

</details>

### Step 282: `Socactor: yodel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins to yodel:  HEY!! CLERICS!! I COULD USE A HEAL!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You think of Julie Andrews and start to yodel.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins to yodel:  HEY!! CLERICS!! I COULD USE A HEAL!!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins to yodel:  HEY!! CLERICS!! I COULD USE A HEAL!!!

<<20>>
```

</details>

### Step 283: `Socactor: yodel self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yodels to himself.  What a sado-masochist.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Well, it's up to you if you want to damage your hearing.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yodels to himself.  What a sado-masochist.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yodels to himself.  What a sado-masochist.

<<20>>
```

</details>

### Step 284: `Socactor: yodel socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yodels to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Socvictim covers his ears as you begin to yodel.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yodels to you...you cringe and turn away.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yodels to Socvictim.

<<20>>
```

</details>

### Step 285: `Socactor: faint`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor faints.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You faint.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor faints.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor faints.

<<20>>
```

</details>

### Step 286: `Socactor: faint self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 287: `Socactor: faint socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor faints into Socvictim's open arms.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You faint into his arms.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor just fainted into YOUR arms.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor faints into Socvictim's open arms.

<<20>>
```

</details>

### Step 288: `Socactor: pinch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor says, 'A pinch of this and a dab of that.'

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You say, 'A pinch of this, and a dab of that.'

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor says, 'A pinch of this and a dab of that.'

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor says, 'A pinch of this and a dab of that.'

<<20>>
```

</details>

### Step 289: `Socactor: pinch self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches himself to see if he is dreaming!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pinch yourself to see if you are dreaming!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches himself to see if he is dreaming!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches himself to see if he is dreaming!

<<20>>
```

</details>

### Step 290: `Socactor: pinch socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches Socvictim's bottom and grins.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You squeeze his bottom and grin.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches your bottom and grins.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches Socvictim's bottom and grins.

<<20>>
```

</details>

### Step 291: `Socactor: stroke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes vague stroking motions.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stroke the air vaguely.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes vague stroking motions.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes vague stroking motions.

<<20>>
```

</details>

### Step 292: `Socactor: stroke self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 292.1 (Harnessimp): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171).

Timing hunk 292.2 (Socvictim): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171).

Timing hunk 292.3 (Socwatcher): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
#␠

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 292.4 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171). @@
-#␠
-
-<<20>>␠
```

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are about to do something you'd rather not be caught doing.

<<20>>
```

</details>

#### Socvictim

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
#␠

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 292.5 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171). @@
-#␠
-
-<<20>>␠
```

#### Socwatcher

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
#␠

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 292.6 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171). @@
-#␠
-
-<<20>>␠
```

### Step 293: `Socactor: stroke socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim exhales sharply and suddenly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You gently stroke his inner thigh.  Socvictim inhales sharply.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gently strokes your inner thigh.  You inhale sharply.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim exhales sharply and suddenly.

<<20>>
```

</details>

### Step 294: `Socactor: apologize`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor apologizes profusely.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You apologize until you are blue in the face.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor apologizes profusely.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor apologizes profusely.

<<20>>
```

</details>

### Step 295: `Socactor: apologize self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 296: `Socactor: apologize socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor apologizes to Socvictim with a very sincere look on his face.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You might as well apologize because he sure as hell won't.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor apologizes to you and begs for forgiveness.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor apologizes to Socvictim with a very sincere look on his face.

<<20>>
```

</details>

### Step 297: `Socactor: caress`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks for someone to caress.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who do you wish to caress?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks for someone to caress.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks for someone to caress.

<<20>>
```

</details>

### Step 298: `Socactor: caress self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 299: `Socactor: caress socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tenderly caresses Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tenderly caress him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tenderly caresses your body.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tenderly caresses Socvictim.

<<20>>
```

</details>

### Step 300: `Socactor: stagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor staggers blindly around the room.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stagger blindly around the room.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor staggers blindly around the room.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor staggers blindly around the room.

<<20>>
```

</details>

### Step 301: `Socactor: stagger self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 302: `Socactor: stagger socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor staggers into Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stagger toward Socvictim as the room begins to spin.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor staggers blindly into you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor staggers into Socvictim.

<<20>>
```

</details>

### Step 303: `Socactor: snort`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snort derisively.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively.

<<20>>
```

</details>

### Step 304: `Socactor: snort self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively at hisself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snort derisively at yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively at hisself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively at hisself.

<<20>>
```

</details>

### Step 305: `Socactor: snort socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You snort derisively at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snorts derisively at Socvictim.

<<20>>
```

</details>

### Step 306: `Socactor: slobber`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slobbers all over himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You slobber down your front.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slobbers all over himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slobbers all over himself.

<<20>>
```

</details>

### Step 307: `Socactor: slobber self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 308: `Socactor: slobber socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slobbers on Socvictim  **Yuck**

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You slobber on Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slobbers disgustingly on you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slobbers on Socvictim  **Yuck**

<<20>>
```

</details>

### Step 309: `Socactor: blink`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks innocently.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bat your eyelashes.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks innocently.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks innocently.

<<20>>
```

</details>

### Step 310: `Socactor: blink self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You try to convince yourself of your innocence.

<<20>>
```

</details>

### Step 311: `Socactor: blink socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks innocently at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You blink innocently at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks innocently at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks innocently at Socvictim.

<<20>>
```

</details>

### Step 312: `Socactor: tease`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around for someone to tease.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
What a tease.   SHEESH.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around for someone to tease.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around for someone to tease.

<<20>>
```

</details>

### Step 313: `Socactor: tease self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor teases himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tease yourself. NYAH NYAH NYAH.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor teases himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor teases himself.

<<20>>
```

</details>

### Step 314: `Socactor: tease socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sticks his tongue out at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tease Socvictim in a playful way.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sticks his tongue out at you, what a DORK!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sticks his tongue out at Socvictim.

<<20>>
```

</details>

### Step 315: `Socactor: knee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cocks one knee threateningly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise one knee, preparing to do justice...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cocks one knee threateningly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cocks one knee threateningly.

<<20>>
```

</details>

### Step 316: `Socactor: knee self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
What ARE you thinking !?!??!?!?!?!

<<20>>
```

</details>

### Step 317: `Socactor: knee socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim doubles over in pain as Socactor knees him in the groin!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You knee him hard in the groin.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor suddenly knees you in the groin!  You fall to your knees in agony.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim doubles over in pain as Socactor knees him in the groin!

<<20>>
```

</details>

### Step 318: `Socactor: flirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is an outrageous flirt.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flirt outrageously.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is an outrageous flirt.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is an outrageous flirt.

<<20>>
```

</details>

### Step 319: `Socactor: flirt self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with himself, wonder what he is trying to accomplish?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flirt with yourself -- what ARE you trying to gain!?!?!?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with himself, wonder what he is trying to accomplish?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with himself, wonder what he is trying to accomplish?

<<20>>
```

</details>

### Step 320: `Socactor: flirt socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with Socvictim, hmmm wonder what he wants? *wink*

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flirt with Socvictim trying to get his attention.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with Socvictim, hmmm wonder what he wants? *wink*

<<20>>
```

</details>

### Step 321: `Socactor: tip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gallantly tips his hat.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tip your hat gallantly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gallantly tips his hat.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gallantly tips his hat.

<<20>>
```

</details>

### Step 322: `Socactor: tip self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 323: `Socactor: tip socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gallantly tips his hat to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tip your hat to Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gallantly tips his hat to you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gallantly tips his hat to Socvictim.

<<20>>
```

</details>

### Step 324: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 70, port 70.
RNG trace: 70 draws in 70 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 325: `Harnessimp: rngseed 1216`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1216.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 326: `Socactor: lust`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor has that look of lust in his eyes --- Get away QUICK!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Your hormones begin to rage.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor has that look of lust in his eyes --- Get away QUICK!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor has that look of lust in his eyes --- Get away QUICK!

<<20>>
```

</details>

### Step 327: `Socactor: lust self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lusts after himself, lonely eh?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Oh, please! You aren't THAT great...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lusts after himself, lonely eh?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lusts after himself, lonely eh?

<<20>>
```

</details>

### Step 328: `Socactor: lust socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks lustily at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You have lust after Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lusts after your delectable body.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks lustily at Socvictim.

<<20>>
```

</details>

### Step 329: `Socactor: flutter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flutters his eyelashes seductively.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flutter your eyelashes seductively.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flutters his eyelashes seductively.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flutters his eyelashes seductively.

<<20>>
```

</details>

### Step 330: `Socactor: flutter self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 331: `Socactor: flutter socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with Socvictim, flutters his eyelashes at him.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flutter your eyelashes at Socvictim, trying to be seductive.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flutters his eyelashes at you coyly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flirts with Socvictim, flutters his eyelashes at him.

<<20>>
```

</details>

### Step 332: `Socactor: bark`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks like a dog. GO DAWGS SIC 'EM!!! WOOF! WOOF! WOOF! WOOF!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bark loudly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks like a dog. GO DAWGS SIC 'EM!!! WOOF! WOOF! WOOF! WOOF!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks like a dog. GO DAWGS SIC 'EM!!! WOOF! WOOF! WOOF! WOOF!

<<20>>
```

</details>

### Step 333: `Socactor: bark self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks at himself and cowers in fear.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bark at yourself and jump back in fear.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks at himself and cowers in fear.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks at himself and cowers in fear.

<<20>>
```

</details>

### Step 334: `Socactor: bark socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks at Socvictim scaring him senseless.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bark at Socvictim scaring him silly -- SHAME ON YOU!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks loudly at you, you back away, because he might bite too!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor barks at Socvictim scaring him senseless.

<<20>>
```

</details>

### Step 335: `Socactor: howl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls at the moon.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You howl at the moon.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls at the moon.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls at the moon.

<<20>>
```

</details>

### Step 336: `Socactor: howl self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 337: `Socactor: howl socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You howl soulfully at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls soulfully at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls at Socvictim.

<<20>>
```

</details>

### Step 338: `Socactor: babble`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles endlessly, won't he EVER shut up?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You babble endlessly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles endlessly, won't he EVER shut up?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles endlessly, won't he EVER shut up?

<<20>>
```

</details>

### Step 339: `Socactor: babble self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles quietly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You babble on and on to yourself, FINALLY! someone who LISTENS!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles quietly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles quietly to himself.

<<20>>
```

</details>

### Step 340: `Socactor: babble socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles to Socvictim for what seems an eternity, how can Socvictim stand it?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You babble to Socvictim for hours on end.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles at you. You nod mechanically, hoping he will shut up soon.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor babbles to Socvictim for what seems an eternity, how can Socvictim stand it?

<<20>>
```

</details>

### Step 341: `Socactor: ramble`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rambles on about a boring exploit.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You ramble on and on.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rambles on about a boring exploit.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rambles on about a boring exploit.

<<20>>
```

</details>

### Step 342: `Socactor: ramble self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 343: `Socactor: ramble socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blithers on and on to Socvictim about something.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You ramble on to Socvictim about your past adventures.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tells you a rather boring tale, you feign interest.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blithers on and on to Socvictim about something.

<<20>>
```

</details>

### Step 344: `Socactor: hush`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor requests everyone quiet down.  Shhhhhhhhhhh...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
SHHHHHHHHHHHHHHHHHHHHHH

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor requests everyone quiet down.  Shhhhhhhhhhh...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor requests everyone quiet down.  Shhhhhhhhhhh...

<<20>>
```

</details>

### Step 345: `Socactor: hush self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor covers his mouth in an attempt to silence himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You realize you are loud and obnoxious and try to silence yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor covers his mouth in an attempt to silence himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor covers his mouth in an attempt to silence himself.

<<20>>
```

</details>

### Step 346: `Socactor: hush socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nicely asks Socvictim to be more quiet.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nicely ask Socvictim to be more quiet.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kindly requests that you please quiet down.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nicely asks Socvictim to be more quiet.

<<20>>
```

</details>

### Step 347: `Socactor: threaten`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

You feel threatened in the presence of the great Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You threaten everyone with your overwhelming presence.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You feel threatened in the presence of the great Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

You feel threatened in the presence of the great Socactor.

<<20>>
```

</details>

### Step 348: `Socactor: threaten self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 349: `Socactor: threaten socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor threatens Socvictim forcefully.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand tall as you threaten Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor threatens you...oooooooh scary *laugh*

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor threatens Socvictim forcefully.

<<20>>
```

</details>

### Step 350: `Socactor: roll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls his eyes, disgusted.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You roll your eyes in disgust.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls his eyes, disgusted.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls his eyes, disgusted.

<<20>>
```

</details>

### Step 351: `Socactor: roll self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
At whom do you wish to roll your eyes?

<<20>>
```

</details>

### Step 352: `Socactor: roll socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls his eyes in disgust at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim and roll your eyes in disgust.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls his eyes at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls his eyes in disgust at Socvictim.

<<20>>
```

</details>

### Step 353: `Socactor: swoon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swoons in absolute ecstasy.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You swoon.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swoons in absolute ecstasy.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor swoons in absolute ecstasy.

<<20>>
```

</details>

### Step 354: `Socactor: swoon self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 355: `Socactor: swoon socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and swoons in ecstasy.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim and swoon in ecstasy.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you and swoons in ecstasy.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and swoons in ecstasy.

<<20>>
```

</details>

### Step 356: `Socactor: bird`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flicks a bird at no one in particular.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flick a bird...How obscene!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flicks a bird at no one in particular.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flicks a bird at no one in particular.

<<20>>
```

</details>

### Step 357: `Socactor: bird self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 358: `Socactor: bird socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives Socvictim the bird.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shoot a bird at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives you the bird...What an ass!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives Socvictim the bird.

<<20>>
```

</details>

### Step 359: `Socactor: eyebrow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises an eyebrow.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise an eyebrow at the notion.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises an eyebrow.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises an eyebrow.

<<20>>
```

</details>

### Step 360: `Socactor: eyebrow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 361: `Socactor: eyebrow socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises an eyebrow at Socvictim's weird actions.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise your eyebrow at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises an eyebrow at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises an eyebrow at Socvictim's weird actions.

<<20>>
```

</details>

### Step 362: `Socactor: serenade`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his voice to serenade the world.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise your voice in a loud serenade to your invisible love.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his voice to serenade the world.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his voice to serenade the world.

<<20>>
```

</details>

### Step 363: `Socactor: serenade self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor serenades himself.  What an ego!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sing a loud serenade to yourself.  What type of person are you?!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor serenades himself.  What an ego!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor serenades himself.  What an ego!

<<20>>
```

</details>

### Step 364: `Socactor: serenade socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his voice in a loving serenade to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise your voice in a loving serenade to Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor serenades you, you are swept away by his voice.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his voice in a loving serenade to Socvictim.

<<20>>
```

</details>

### Step 365: `Socactor: grimace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces painfully at the thought.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grimace painfully at the thought.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces painfully at the thought.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces painfully at the thought.

<<20>>
```

</details>

### Step 366: `Socactor: grimace self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces painfully to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grimace painfully at your thoughts.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces painfully to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces painfully to himself.

<<20>>
```

</details>

### Step 367: `Socactor: grimace socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces at Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grimace at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces at you.  What could be wrong?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grimaces at Socactor.

<<20>>
```

</details>

### Step 368: `Socactor: boggle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles at the concept.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You boggle at the concept.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles at the concept.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles at the concept.

<<20>>
```

</details>

### Step 369: `Socactor: boggle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles quietly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You boggle at yourself.  Hmmm...intriguing.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles quietly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles quietly to himself.

<<20>>
```

</details>

### Step 370: `Socactor: boggle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You boggle at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boggles at Socvictim.

<<20>>
```

</details>

### Step 371: `Socactor: beckon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons for everyone to follow.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You beckon for everyone to follow.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons for everyone to follow.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons for everyone to follow.

<<20>>
```

</details>

### Step 372: `Socactor: beckon self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons to his shadow to follow.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You beckon to your shadow to follow.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons to his shadow to follow.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons to his shadow to follow.

<<20>>
```

</details>

### Step 373: `Socactor: beckon socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons Socvictim to follow...hmmm what's going on?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You beckon for Socvictim to follow -- sure hope they do!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons for you to follow.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beckons Socvictim to follow...hmmm what's going on?

<<20>>
```

</details>

### Step 374: `Socactor: wonder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gets a blank stare on his face.  What could he be wondering about?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wonder about how things could have been.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gets a blank stare on his face.  What could he be wondering about?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gets a blank stare on his face.  What could he be wondering about?

<<20>>
```

</details>

### Step 375: `Socactor: wonder self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

A blank stare crosses Socactor's face.  What could he be wondering about?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wonder about yourself and your purpose here.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

A blank stare crosses Socactor's face.  What could he be wondering about?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

A blank stare crosses Socactor's face.  What could he be wondering about?

<<20>>
```

</details>

### Step 376: `Socactor: wonder socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and wonders....

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim and wonder what will happen.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you quizzically.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and wonders....

<<20>>
```

</details>

### Step 377: `Socactor: worry`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

A troubled look suddenly crosses Socactor's face.  Wonder what's wrong?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You worry about what's going to happen.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

A troubled look suddenly crosses Socactor's face.  Wonder what's wrong?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

A troubled look suddenly crosses Socactor's face.  Wonder what's wrong?

<<20>>
```

</details>

### Step 378: `Socactor: worry self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

A troubled look suddenly crosses Socactor's face.  Wonder what's wrong?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You worry about what's going to happen.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

A troubled look suddenly crosses Socactor's face.  Wonder what's wrong?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

A troubled look suddenly crosses Socactor's face.  Wonder what's wrong?

<<20>>
```

</details>

### Step 379: `Socactor: worry socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim with a troubled gaze.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim worriedly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you worriedly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim with a troubled gaze.

<<20>>
```

</details>

### Step 380: `Socactor: drool`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools all over himself -- making a TERRIBLE mess!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You drool down the front of your shirt.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools all over himself -- making a TERRIBLE mess!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools all over himself -- making a TERRIBLE mess!

<<20>>
```

</details>

### Step 381: `Socactor: drool self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools all over himself -- making a TERRIBLE mess!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You drool down the front of your shirt.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools all over himself -- making a TERRIBLE mess!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools all over himself -- making a TERRIBLE mess!

<<20>>
```

</details>

### Step 382: `Socactor: drool socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools upon Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You drool messily on Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you lustily and drools.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drools upon Socvictim.

<<20>>
```

</details>

### Step 383: `Socactor: nod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nod.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods.

<<20>>
```

</details>

### Step 384: `Socactor: nod self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods quietly to himself.  What a wacko.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to nod at yourself and get dizzy instead.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods quietly to himself.  What a wacko.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods quietly to himself.  What a wacko.

<<20>>
```

</details>

### Step 385: `Socactor: nod socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nod at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods at you in agreement.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods at Socvictim.

<<20>>
```

</details>

### Step 386: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 66, port 66.
RNG trace: 66 draws in 66 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 387: `Harnessimp: rngseed 1217`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1217.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 388: `Socactor: purr`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor purrs contentedly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
MMMMMMEEEEEEEEEOOOOOOOOOOOOOWWWWWWWWWWW!!!!!!!!!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor purrs contentedly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor purrs contentedly.

<<20>>
```

</details>

### Step 389: `Socactor: purr self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor purrs contentedly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You purr quietly to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor purrs contentedly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor purrs contentedly to himself.

<<20>>
```

</details>

### Step 390: `Socactor: purr socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs against Socvictim and purrs contentedly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You rub up against Socvictim and purr contentedly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs up against you and purrs contentedly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs against Socvictim and purrs contentedly.

<<20>>
```

</details>

### Step 391: `Socactor: point`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points excitedly!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You point in every direction.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points excitedly!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points excitedly!

<<20>>
```

</details>

### Step 392: `Socactor: point self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points at himself, obviously very confused.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You point at yourself, obviously very confused.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points at himself, obviously very confused.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points at himself, obviously very confused.

<<20>>
```

</details>

### Step 393: `Socactor: point socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points excitedly at Socvictim!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You point at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points at you.  How rude!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor points excitedly at Socvictim!

<<20>>
```

</details>

### Step 394: `Socactor: rub`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs his hands together in greedy anticipation.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You rub your hands together in greedy anticipation.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs his hands together in greedy anticipation.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs his hands together in greedy anticipation.

<<20>>
```

</details>

### Step 395: `Socactor: rub self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs himself...what a creep!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You rub yourself...lingering a little too long in some places.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs himself...what a creep!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs himself...what a creep!

<<20>>
```

</details>

### Step 396: `Socactor: rub socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives Socvictim a nice long rubdown.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You give Socvictim a nice, long, kinky rubdown.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives you a rubdown, running his hands over your tense shoulders...Mmmm...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives Socvictim a nice long rubdown.

<<20>>
```

</details>

### Step 397: `Socactor: bleed`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor weakly bleeds all over the floor.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bleed profusely -- making a horrible mess!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor weakly bleeds all over the floor.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor weakly bleeds all over the floor.

<<20>>
```

</details>

### Step 398: `Socactor: bleed self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bleeds profusely all over himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bleed all over yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bleeds profusely all over himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bleeds profusely all over himself.

<<20>>
```

</details>

### Step 399: `Socactor: bleed socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bleeds on Socvictim.  Watch out, YOU might be next!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bleed on Socvictim -- ewww!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bleeds on you -- ewww!  Get away!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bleeds on Socvictim.  Watch out, YOU might be next!

<<20>>
```

</details>

### Step 400: `Socactor: highfive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wildly high fives the air, looking very foolish -- very foolish indeed.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You jump in the air and give a BIG high five to...umm...absolutely nothing.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wildly high fives the air, looking very foolish -- very foolish indeed.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wildly high fives the air, looking very foolish -- very foolish indeed.

<<20>>
```

</details>

### Step 401: `Socactor: highfive self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to high five himself, but ends up looking foolish instead.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You try to give yourself a high five.  What ARE you thinking?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to high five himself, but ends up looking foolish instead.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to high five himself, but ends up looking foolish instead.

<<20>>
```

</details>

### Step 402: `Socactor: highfive socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor enthusiastically high-five's Socvictim!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You jump in the air and give a BIG high five to Socvictim!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives you a BIG high five!  Way to go!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor enthusiastically high-five's Socvictim!

<<20>>
```

</details>

### Step 403: `Socactor: propose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor proposes to everyone in the room.  Very odd.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You propose to everyone in the room.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor proposes to everyone in the room.  Very odd.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor proposes to everyone in the room.  Very odd.

<<20>>
```

</details>

### Step 404: `Socactor: propose self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor proposes to himself -- how narcissistic!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are SO full of yourself!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor proposes to himself -- how narcissistic!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor proposes to himself -- how narcissistic!

<<20>>
```

</details>

### Step 405: `Socactor: propose socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gets on one knee and proposes to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You kneel and romantically propose to Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gets down on one knee and romantically proposes to you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gets on one knee and proposes to Socvictim.

<<20>>
```

</details>

### Step 406: `Socactor: peer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers around himself intently.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You peer around yourself intently.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers around himself intently.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers around himself intently.

<<20>>
```

</details>

### Step 407: `Socactor: peer self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers at himself, crossing his eyes in the process.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a little cross-eyed with your attempts to stare yourself down.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers at himself, crossing his eyes in the process.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers at himself, crossing his eyes in the process.

<<20>>
```

</details>

### Step 408: `Socactor: peer socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers intently at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You peer intently at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers at you intently.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers intently at Socvictim.

<<20>>
```

</details>

### Step 409: `Socactor: worship`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor prostrates himself and worships the gods!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You prostrate yourself and worship the gods!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor prostrates himself and worships the gods!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor prostrates himself and worships the gods!

<<20>>
```

</details>

### Step 410: `Socactor: worship self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor worships himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You worship yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor worships himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor worships himself.

<<20>>
```

</details>

### Step 411: `Socactor: worship socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls on his knees and worships Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fall on your knees and worship Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls to the ground and worships you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls on his knees and worships Socvictim.

<<20>>
```

</details>

### Step 412: `Socactor: bearhug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Whom do you wish to bearhug?

<<20>>
```

</details>

### Step 413: `Socactor: bearhug self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself as tightly as possible.  Looks like he could use a hand.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You vainly clutch yourself in a bearhug for consolation.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself as tightly as possible.  Looks like he could use a hand.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself as tightly as possible.  Looks like he could use a hand.

<<20>>
```

</details>

### Step 414: `Socactor: bearhug socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor encompasses Socvictim in an ENORMOUS bearhug!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You overwhelm Socvictim with a great, big, hulking bearhug.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clutches you tightly in an overwhelming bearhug!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor encompasses Socvictim in an ENORMOUS bearhug!

<<20>>
```

</details>

### Step 415: `Socactor: innocent`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around and whistles innocently.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You innocently whistle a tune.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around and whistles innocently.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around and whistles innocently.

<<20>>
```

</details>

### Step 416: `Socactor: innocent self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 417: `Socactor: innocent socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bats his eyelashes innocently at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim and bat your eyelashes -- the picture of innocence!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you and innocently bats his eyelashes.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bats his eyelashes innocently at Socvictim.

<<20>>
```

</details>

### Step 418: `Socactor: collapse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dramatically collapses to the floor from exhaustion.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You collapse on the floor from exhaustion.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dramatically collapses to the floor from exhaustion.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dramatically collapses to the floor from exhaustion.

<<20>>
```

</details>

### Step 419: `Socactor: collapse self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 420: `Socactor: collapse socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor collapses right into Socvictim's arms.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You collapse right into Socvictim's arms.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Suddenly, Socactor collapses into your arms from exhaustion.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor collapses right into Socvictim's arms.

<<20>>
```

</details>

### Step 421: `Socactor: stretch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stretches luxuriously.  Kinda makes you want to doesn't it?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You lean back and streeeeeettch your arms and legs.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stretches luxuriously.  Kinda makes you want to doesn't it?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stretches luxuriously.  Kinda makes you want to doesn't it?

<<20>>
```

</details>

### Step 422: `Socactor: stretch self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 423: `Socactor: stretch socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 424: `Socactor: spam`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rests in a corner and mutters 'spam' quietly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mutter, 'spam' quietly to yourself again and again.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rests in a corner and mutters 'spam' quietly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rests in a corner and mutters 'spam' quietly to himself.

<<20>>
```

</details>

### Step 425: `Socactor: spam self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 426: `Socactor: spam socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spams Socvictim!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You SPAM Socvictim mercilessly!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You've been SPAMMED by Socactor!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spams Socvictim!

<<20>>
```

</details>

### Step 427: `Socactor: boast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts loudly in a pigheaded fashion.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You boast loudly of all your amazing accomplishments.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts loudly in a pigheaded fashion.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts loudly in a pigheaded fashion.

<<20>>
```

</details>

### Step 428: `Socactor: boast self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts to himself -- what an ego!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You boast to yourself of all your great feats!  Your own biggest fan.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts to himself -- what an ego!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts to himself -- what an ego!

<<20>>
```

</details>

### Step 429: `Socactor: boast socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You boast to Socvictim of all your great deeds.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Once again, Socactor boasts to you, what a bloated ego!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor boasts to Socvictim.

<<20>>
```

</details>

### Step 430: `Socactor: squirm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squirms uncontrollably, suddenly looking very uncomfortable.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You squirm uncontrollably in your consternation.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squirms uncontrollably, suddenly looking very uncomfortable.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squirms uncontrollably, suddenly looking very uncomfortable.

<<20>>
```

</details>

### Step 431: `Socactor: squirm self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 432: `Socactor: squirm socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and squirms with delight.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim and squirm with delight.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you and squirms with delight.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and squirms with delight.

<<20>>
```

</details>

### Step 433: `Socactor: moo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor turns cowlike eyes on you, chews his cud, and moos plaintively.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You chew your cud and moo plaintively.  Muh-OOOOO!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor turns cowlike eyes on you, chews his cud, and moos plaintively.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor turns cowlike eyes on you, chews his cud, and moos plaintively.

<<20>>
```

</details>

### Step 434: `Socactor: moo self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is mooing at himself again...  You look for an exit...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You settle down into the center of your bovine Zen; the foolish world thinks you're just mooing.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is mooing at himself again...  You look for an exit...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is mooing at himself again...  You look for an exit...

<<20>>
```

</details>

### Step 435: `Socactor: moo socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Slowly, Socactor looks at Socvictim, chews his cud, and muh-OOOOs!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You focus all your bovine Zen on Socvictim, and speak your thoughts.  Muh-OOOOO!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor moos at you.  What could that possibly mean?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Slowly, Socactor looks at Socvictim, chews his cud, and muh-OOOOs!

<<20>>
```

</details>

### Step 436: `Socactor: moon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drops his pants and gives you the vertical smile!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop your drawers and moon everyone in the room!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drops his pants and gives you the vertical smile!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drops his pants and gives you the vertical smile!

<<20>>
```

</details>

### Step 437: `Socactor: moon self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nearly goes into convulsions while trying to moon himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You try to moon yourself, but you can't see your A** that well.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nearly goes into convulsions while trying to moon himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nearly goes into convulsions while trying to moon himself.

<<20>>
```

</details>

### Step 438: `Socactor: moon socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drops his pants and rudely moons Socvictim!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bend over and moon Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bends over and gives you the vertical smile!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor drops his pants and rudely moons Socvictim!

<<20>>
```

</details>

### Step 439: `Socactor: goose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who would you like to goose?

<<20>>
```

</details>

### Step 440: `Socactor: goose self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches himself on the rear.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pinch yourself on the rear, you must be desperate.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches himself on the rear.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pinches himself on the rear.

<<20>>
```

</details>

### Step 441: `Socactor: goose socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches around Socvictim's backside and gooses him tenderly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tenderly goose Socvictim on the tush.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gooses you tenderly!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches around Socvictim's backside and gooses him tenderly.

<<20>>
```

</details>

### Step 442: `Socactor: wince`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winces in agony.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wince in agony.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winces in agony.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winces in agony.

<<20>>
```

</details>

### Step 443: `Socactor: wince self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 444: `Socactor: wince socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winces at Socvictim's remark.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim and wince at his remark.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winces at your remark.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winces at Socvictim's remark.

<<20>>
```

</details>

### Step 445: `Socactor: type`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws his hands up in disgust at his lousy typing skills!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't type for crap tonight!  You give up in frustration!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws his hands up in disgust at his lousy typing skills!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws his hands up in disgust at his lousy typing skills!

<<20>>
```

</details>

### Step 446: `Socactor: type self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 447: `Socactor: type socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 448: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 78, port 78.
RNG trace: 78 draws in 76 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 449: `Harnessimp: rngseed 1218`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1218.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 450: `Socactor: brb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor will be right back!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Hope to see you soon!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor will be right back!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor will be right back!

<<20>>
```

</details>

### Step 451: `Socactor: brb self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 452: `Socactor: brb socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 453: `Socactor: mutter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mutters something quietly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mutter quietly to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mutters something quietly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mutters something quietly to himself.

<<20>>
```

</details>

### Step 454: `Socactor: mutter self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mutters something quietly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mutter quietly to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mutters something quietly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mutters something quietly to himself.

<<20>>
```

</details>

### Step 455: `Socactor: mutter socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and mutters something nasty under his breath.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mutter something to Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you and mutters something nasty under his breath.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and mutters something nasty under his breath.

<<20>>
```

</details>

### Step 456: `Socactor: rofl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls to the ground and rolls around laughing hysterically.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You roll on the floor, laughing hysterically.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls to the ground and rolls around laughing hysterically.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor falls to the ground and rolls around laughing hysterically.

<<20>>
```

</details>

### Step 457: `Socactor: rofl self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 458: `Socactor: rofl socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls on the floor laughing at Socvictim's antics!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fall to the floor laughing at Socvictim's remark.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls on the floor laughing at your antics!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rolls on the floor laughing at Socvictim's antics!

<<20>>
```

</details>

### Step 459: `Socactor: sob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs in misery.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sob quietly to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs in misery.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs in misery.

<<20>>
```

</details>

### Step 460: `Socactor: sob self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 461: `Socactor: sob socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs quietly to himself because Socvictim was a jerk!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sob quietly to yourself because Socvictim has hurt your feelings so badly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You feel like a cad because you've made Socactor sob.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sobs quietly to himself because Socvictim was a jerk!

<<20>>
```

</details>

### Step 462: `Socactor: pant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pants lustily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pant lustily.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pants lustily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pants lustily.

<<20>>
```

</details>

### Step 463: `Socactor: pant self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 464: `Socactor: pant socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and pants lustily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pant lustily at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you and pants lustily...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at Socvictim and pants lustily.

<<20>>
```

</details>

### Step 465: `Socactor: whine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines pathetically to anyone who will listen.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whine to anyone who will listen to you.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines pathetically to anyone who will listen.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines pathetically to anyone who will listen.

<<20>>
```

</details>

### Step 466: `Socactor: whine self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines to himself.  At least he isn't bitching to YOU.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whine to yourself, probably the only one who will listen.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines to himself.  At least he isn't bitching to YOU.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines to himself.  At least he isn't bitching to YOU.

<<20>>
```

</details>

### Step 467: `Socactor: whine socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines pathetically to Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whine to him, hoping desperately that at least he will give a damn.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines pathetically to you.  What a loser!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whines pathetically to Socvictim.

<<20>>
```

</details>

### Step 468: `Socactor: flex`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flexes his muscles...what a stud!?!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flex your muscles proudly!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flexes his muscles...what a stud!?!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flexes his muscles...what a stud!?!

<<20>>
```

</details>

### Step 469: `Socactor: flex self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 470: `Socactor: flex socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flexes his muscles, in a vain attempt to impress Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You show off to Socvictim, flexing your muscles proudly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flexes his muscles in a vain attempt to show off to you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flexes his muscles, in a vain attempt to impress Socvictim.

<<20>>
```

</details>

### Step 471: `Socactor: embrace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who would you like to embrace?

<<20>>
```

</details>

### Step 472: `Socactor: embrace self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to console himself by wrapping his arms around himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You try to console yourself with a loving embrace.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to console himself by wrapping his arms around himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to console himself by wrapping his arms around himself.

<<20>>
```

</details>

### Step 473: `Socactor: embrace socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wraps his arms around Socvictim in a warm and loving embrace.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wrap your arms around Socvictim in a warm and loving embrace.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor takes you in his arms in a warm and loving embrace.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wraps his arms around Socvictim in a warm and loving embrace.

<<20>>
```

</details>

### Step 474: `Socactor: duck`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks defensively.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
DUCK!!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks defensively.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks defensively.

<<20>>
```

</details>

### Step 475: `Socactor: duck self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 476: `Socactor: duck socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks, anticipating Socvictim's reaction.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You duck defensively, anticipating the oncoming swipe from Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks, please oh please don't hit him!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks, anticipating Socvictim's reaction.

<<20>>
```

</details>

### Step 477: `Socactor: bonk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
***BONK!!!***

<<20>>
```

</details>

### Step 478: `Socactor: bonk self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks himself and grimaces in pain.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bonk yourself, fool that you are.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks himself and grimaces in pain.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks himself and grimaces in pain.

<<20>>
```

</details>

### Step 479: `Socactor: bonk socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks Socvictim on the head for being such an UTTER moron.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bonk Socvictim on the head for being such a moron.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks you on the head for being so foolish.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks Socvictim on the head for being such an UTTER moron.

<<20>>
```

</details>

### Step 480: `Socactor: squeal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lets out a sudden squeal of delight!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You squeal with delight!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lets out a sudden squeal of delight!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lets out a sudden squeal of delight!

<<20>>
```

</details>

### Step 481: `Socactor: squeal self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 482: `Socactor: squeal socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeals with delight at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at Socvictim and squeal with delight!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at you and squeals with delight!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor squeals with delight at Socvictim.

<<20>>
```

</details>

### Step 483: `Socactor: tackle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You're going to tackle everyone in the room?!

<<20>>
```

</details>

### Step 484: `Socactor: tackle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 485: `Socactor: tackle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor playfully tackles Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tackle Socvictim playfully.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor brings you down in a playful tackle!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor playfully tackles Socvictim.

<<20>>
```

</details>

### Step 486: `Socactor: spit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits in utter disgust!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You spit in utter disgust.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits in utter disgust!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits in utter disgust!

<<20>>
```

</details>

### Step 487: `Socactor: spit self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits on himself...what a sicko!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You spit on yourself, pretty nasty eh?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits on himself...what a sicko!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits on himself...what a sicko!

<<20>>
```

</details>

### Step 488: `Socactor: spit socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits on Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You spit on Socvictim...you're gross!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits on you -- how gross!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor spits on Socvictim.

<<20>>
```

</details>

### Step 489: `Socactor: life`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to get a life, and fails.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You try to get a life, and fail.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to get a life, and fails.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries to get a life, and fails.

<<20>>
```

</details>

### Step 490: `Socactor: life self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor attempts to give himself a life, but has none to spare.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
But you have none to give!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor attempts to give himself a life, but has none to spare.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor attempts to give himself a life, but has none to spare.

<<20>>
```

</details>

### Step 491: `Socactor: life socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim needs to get a life!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Socvictim needs to get a life!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You need to get a life!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim needs to get a life!

<<20>>
```

</details>

### Step 492: `Socactor: mosh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor moshes insanely around the room!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mosh insanely around the room!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor moshes insanely around the room!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor moshes insanely around the room!

<<20>>
```

</details>

### Step 493: `Socactor: mosh self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws himself on the floor, grinding himself into a bloody pulp

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Masochist!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws himself on the floor, grinding himself into a bloody pulp

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws himself on the floor, grinding himself into a bloody pulp

<<20>>
```

</details>

### Step 494: `Socactor: mosh socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces off of Socvictim in a vain attempt to mosh... what a LOSER.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mosh sadistically against Socvictim ... you WILL be punished.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slams into you, moshing painfully against you.  That REALLY hurts!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces off of Socvictim in a vain attempt to mosh... what a LOSER.

<<20>>
```

</details>

### Step 495: `Socactor: flinch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flinches in obvious pain... you wonder what he did THIS time.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
EEEK... You flinch in obvious pain.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flinches in obvious pain... you wonder what he did THIS time.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flinches in obvious pain... you wonder what he did THIS time.

<<20>>
```

</details>

### Step 496: `Socactor: flinch self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twitches violently, shocked at his own behavior.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't belive what you've done...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twitches violently, shocked at his own behavior.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twitches violently, shocked at his own behavior.

<<20>>
```

</details>

### Step 497: `Socactor: flinch socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sneaks a glance at Socvictim and flinches.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Don't you wish you could just crawl under a rock and die?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flinches in response to your cold rebuke.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sneaks a glance at Socvictim and flinches.

<<20>>
```

</details>

### Step 498: `Socactor: air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor air-guitars like a mad man ... EXCELLENT!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grab your air guitar and play for all you're worth.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor air-guitars like a mad man ... EXCELLENT!!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor air-guitars like a mad man ... EXCELLENT!!!

<<20>>
```

</details>

### Step 499: `Socactor: air self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You play softly to yourself.

<<20>>
```

</details>

### Step 500: `Socactor: air socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is surrounded by air groupies.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hope he appreciates your (total lack of) talent.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor plays a most excellent tune for you on his most excellent air guitar.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is surrounded by air groupies.

<<20>>
```

</details>

### Step 501: `Socactor: tweak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Tweak who?

<<20>>
```

</details>

### Step 502: `Socactor: tweak self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't DO that.

<<20>>
```

</details>

### Step 503: `Socactor: tweak socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tweaked Socvictim's cheek... don't they look so adorable together?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You gently tweak his cheek.  Isn't he so CUTE?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lovingly tweaks your cheek.  It reminds you of Grandma... sniff...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tweaked Socvictim's cheek... don't they look so adorable together?

<<20>>
```

</details>

### Step 504: `Socactor: peck`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Wouldn't you like to do that to a person, or do you prefer air?

<<20>>
```

</details>

### Step 505: `Socactor: peck self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries in vain to wrap his lips around his cheeks.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You must REALLY like yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries in vain to wrap his lips around his cheeks.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tries in vain to wrap his lips around his cheeks.

<<20>>
```

</details>

### Step 506: `Socactor: peck socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles and gives Socvictim a chaste peck on the cheek.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Risking a slap to the face, you give Socvictim a peck on the cheek.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pecks you on the cheek, how sweet!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles and gives Socvictim a chaste peck on the cheek.

<<20>>
```

</details>

### Step 507: `Socactor: explode`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor turns a deep red, fighting to contain his temper...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel the blood boiling in your veins!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor turns a deep red, fighting to contain his temper...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor turns a deep red, fighting to contain his temper...

<<20>>
```

</details>

### Step 508: `Socactor: explode self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor implodes!!!  Only a grease spot remains where he once stood.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Your soul burns brightly then fades to nothing.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor implodes!!!  Only a grease spot remains where he once stood.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor implodes!!!  Only a grease spot remains where he once stood.

<<20>>
```

</details>

### Step 509: `Socactor: explode socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burns holes through Socvictim with his explosive anger!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel your rage explode deep in the pit of your stomach...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is ANGRY with you... I'd run if I were you!!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor burns holes through Socvictim with his explosive anger!

<<20>>
```

</details>

### Step 510: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 72, port 72.
RNG trace: 72 draws in 72 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 511: `Harnessimp: rngseed 1219`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1219.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 512: `Socactor: raspberry`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor sticks his tongue out, catching a few flies in the process.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stick your tongue out at ... well, no one.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sticks his tongue out, catching a few flies in the process.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sticks his tongue out, catching a few flies in the process.

<<20>>
```

</details>

### Step 513: `Socactor: raspberry self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You try to stick your tongue out at yourself... somehow, it isn't the same.

<<20>>
```

</details>

### Step 514: `Socactor: raspberry socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives Socvictim the raspberry... PHBT!  What a mess... Spit EVERYWHERE!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You give Socvictim the raspberry... and spit all over yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You are splattered with saliva as Socactor gives you the raspberry... HOW RUDE!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives Socvictim the raspberry... PHBT!  What a mess... Spit EVERYWHERE!

<<20>>
```

</details>

### Step 515: `Socactor: flash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips his clothes off and parades naked around the room!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin and strut as you open your coat and show what you've got!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips his clothes off and parades naked around the room!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips his clothes off and parades naked around the room!

<<20>>
```

</details>

### Step 516: `Socactor: flash self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

PERVERT PRESENT!  Socactor is trying to flash himself

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
That's sick.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

PERVERT PRESENT!  Socactor is trying to flash himself

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

PERVERT PRESENT!  Socactor is trying to flash himself

<<20>>
```

</details>

### Step 517: `Socactor: flash socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Cover your eyes, Socactor is exposing himself to Socactor!  EWWWW!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Swiftly you jerk open your jacket, trying to get him to notice you.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You gasp!  Socactor has just revealed his "equipment" to you!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Cover your eyes, Socactor is exposing himself to Socactor!  EWWWW!

<<20>>
```

</details>

### Step 518: `Socactor: strip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins a slow, erotic strip-tease act...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You do a slow strip tease for the people...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins a slow, erotic strip-tease act...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins a slow, erotic strip-tease act...

<<20>>
```

</details>

### Step 519: `Socactor: strip self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't DO that in public!

<<20>>
```

</details>

### Step 520: `Socactor: strip socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs his hands over Socvictims body, slowly stripping away the clothing...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You start to undress Socvictim ... one piece of clothing at a time...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor has started to strip you... woah BABY!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs his hands over Socvictims body, slowly stripping away the clothing...

<<20>>
```

</details>

### Step 521: `Socactor: undress`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins to undress... he is VERY sexy... *Pant*

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You start to undress in the shadows, waiting for someone to notice.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins to undress... he is VERY sexy... *Pant*

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begins to undress... he is VERY sexy... *Pant*

<<20>>
```

</details>

### Step 522: `Socactor: undress self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
A mirror would work better...

<<20>>
```

</details>

### Step 523: `Socactor: undress socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

You feel the temperature of the room rise as Socactor lusts on Socvictim...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You undress him with your eyes... Kinky.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Feeling exposed, you sense Socactor undressing you with his eyes...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

You feel the temperature of the room rise as Socactor lusts on Socvictim...

<<20>>
```

</details>

### Step 524: `Socactor: tongue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly give your tongue a nice workout.

<<20>>
```

</details>

### Step 525: `Socactor: tongue self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slowly tongues himself... ICK.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly tongue yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slowly tongues himself... ICK.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slowly tongues himself... ICK.

<<20>>
```

</details>

### Step 526: `Socactor: tongue socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slides his tongue over Socvictim's body...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Mmmm... you give Socvictim a good working over with your tongue...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wraps his tongue around you, moving it across your young, nubile flesh...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slides his tongue over Socvictim's body...

<<20>>
```

</details>

### Step 527: `Socactor: view`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kicks back and enjoys the view.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sit back and watch the world go by.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kicks back and enjoys the view.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor kicks back and enjoys the view.

<<20>>
```

</details>

### Step 528: `Socactor: view self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 529: `Socactor: view socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 530: `Socactor: grumble`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grumbles and growls. You wonder what's wrong...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grumble distractedly to yourself

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grumbles and growls. You wonder what's wrong...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grumbles and growls. You wonder what's wrong...

<<20>>
```

</details>

### Step 531: `Socactor: grumble self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Why bother?

<<20>>
```

</details>

### Step 532: `Socactor: grumble socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor seems to be a grumpy bear... he is grumbling at poor Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grumble at Socvictim, disgusted with their presence.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is grumbling at you... what'd you do?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor seems to be a grumpy bear... he is grumbling at poor Socvictim.

<<20>>
```

</details>

### Step 533: `Socactor: cheer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cheers and sings... he is just BURSTING with joy!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cheer and dance as the joy within you bursts forth!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cheers and sings... he is just BURSTING with joy!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cheers and sings... he is just BURSTING with joy!

<<20>>
```

</details>

### Step 534: `Socactor: cheer self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor resorts to cheering for himself... how sad.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cheer silently for yourself since nobody else will

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor resorts to cheering for himself... how sad.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor resorts to cheering for himself... how sad.

<<20>>
```

</details>

### Step 535: `Socactor: cheer socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

*Yay!*  Go Socvictim!!!  Socactor cheers him on.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cheer Socvictim on and wish him good luck!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You are cheered on by Socactor... you feel so loved!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

*Yay!*  Go Socvictim!!!  Socactor cheers him on.

<<20>>
```

</details>

### Step 536: `Socactor: plead`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pleads his case to anyone who will listen... You ALMOST feel sorry for his.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You beg and plead to anyone who will listen.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pleads his case to anyone who will listen... You ALMOST feel sorry for his.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pleads his case to anyone who will listen... You ALMOST feel sorry for his.

<<20>>
```

</details>

### Step 537: `Socactor: plead self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 538: `Socactor: plead socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 539: `Socactor: charge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor charges into the fray!  All guts, no brains.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You charge into the fray!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor charges into the fray!  All guts, no brains.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor charges into the fray!  All guts, no brains.

<<20>>
```

</details>

### Step 540: `Socactor: charge self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You run your head into a brick wall.  OUCH!

<<20>>
```

</details>

### Step 541: `Socactor: charge socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks down low, charges forward, and head-butts Socvictim!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
With surprising dexterity, you head-butt Socvictim!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

OOF!  Socactor rammed his head into your stomach!  That HURT.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor ducks down low, charges forward, and head-butts Socvictim!

<<20>>
```

</details>

### Step 542: `Socactor: criticize`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Yes, but who?

<<20>>
```

</details>

### Step 543: `Socactor: criticize self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tears himself apart, cursing his own stupidity.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You criticize yourself profusely.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tears himself apart, cursing his own stupidity.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tears himself apart, cursing his own stupidity.

<<20>>
```

</details>

### Step 544: `Socactor: criticize socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

With a nasty grin, Socactor rips apart Socvictims efforts.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You criticize him with all the warmth of a snake.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor informs you that your attempts need some MAJOR adjustments.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

With a nasty grin, Socactor rips apart Socvictims efforts.

<<20>>
```

</details>

### Step 545: `Socactor: run`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs away in utter terror!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You run away in terror and horror!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs away in utter terror!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs away in utter terror!

<<20>>
```

</details>

### Step 546: `Socactor: run self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks in the mirror, sees his face, and runs away terrified!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Are you THAT ugly?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks in the mirror, sees his face, and runs away terrified!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks in the mirror, sees his face, and runs away terrified!

<<20>>
```

</details>

### Step 547: `Socactor: run socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs away from Socvictim in utter terror and horror!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You run away from Socvictim in complete terror!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs from you, fearing for his life!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor runs away from Socvictim in utter terror and horror!

<<20>>
```

</details>

### Step 548: `Socactor: judge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Yes, but who?

<<20>>
```

</details>

### Step 549: `Socactor: judge self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't REALLY want to do that.

<<20>>
```

</details>

### Step 550: `Socactor: judge socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

On a scale from 1 to 10, Socactor thinks Socvictim is a complete ZERO!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You judge him on a scale of 1 to 10.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor judges your actions on a scale of 1 to 10 and comes up with ZERO!!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

On a scale from 1 to 10, Socactor thinks Socvictim is a complete ZERO!!!

<<20>>
```

</details>

### Step 551: `Socactor: insane`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Before your eyes, Socactor's sanity is slipping away...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel your sanity slipping away...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Before your eyes, Socactor's sanity is slipping away...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Before your eyes, Socactor's sanity is slipping away...

<<20>>
```

</details>

### Step 552: `Socactor: insane self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 553: `Socactor: insane socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 554: `Socactor: cover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor covers his ears to protect them from all the noise.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cover your ears to protect them from the noise.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor covers his ears to protect them from all the noise.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor covers his ears to protect them from all the noise.

<<20>>
```

</details>

### Step 555: `Socactor: cover self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
No... I don't think so.

<<20>>
```

</details>

### Step 556: `Socactor: cover socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at Socvictim and covers his ears.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You glare at Socvictim and cover your ears.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor covers his ears because of you... you are TOO LOUD!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at Socvictim and covers his ears.

<<20>>
```

</details>

### Step 557: `Socactor: flare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flares his nostrils disdainfully.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flare your nostrils disdainfully.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flares his nostrils disdainfully.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flares his nostrils disdainfully.

<<20>>
```

</details>

### Step 558: `Socactor: flare self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
*Sniff*  But you should LOVE yourself!

<<20>>
```

</details>

### Step 559: `Socactor: flare socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flares his nostrils disdainfully at Socvictim and turns up his snobbish nose.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flare your nostrils disdainfully at Socvictim... HOW RUDE!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flares his nostrils disdainfully at you... what'd you DO???

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flares his nostrils disdainfully at Socvictim and turns up his snobbish nose.

<<20>>
```

</details>

### Step 560: `Socactor: head`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses his head haughtily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You toss your head haughtily.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses his head haughtily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses his head haughtily.

<<20>>
```

</details>

### Step 561: `Socactor: head self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Why would you do that?

<<20>>
```

</details>

### Step 562: `Socactor: head socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses her head haughtily at Socvictim... what an ATTITUDE!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You toss your head haughtily at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tossed his head haughtily at you... :(

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses her head haughtily at Socvictim... what an ATTITUDE!

<<20>>
```

</details>

### Step 563: `Socactor: pie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor picks up a pie and tosses it around for a bit.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pick up a pie and toss it around for a bit.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor picks up a pie and tosses it around for a bit.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor picks up a pie and tosses it around for a bit.

<<20>>
```

</details>

### Step 564: `Socactor: pie self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buries his face in the pie, licking the pan clean.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bury your face in the pie... yummmmm!!! :)

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buries his face in the pie, licking the pan clean.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buries his face in the pie, licking the pan clean.

<<20>>
```

</details>

### Step 565: `Socactor: pie socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses a pie at Socvictim and hits him right in the FACE!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You toss a pie at Socvictim and hit him right in the FACE!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tossed a pie in your face... and now you are all covered in GOO!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses a pie at Socvictim and hits him right in the FACE!

<<20>>
```

</details>

### Step 566: `Socactor: cower`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in a corner and whimpers softly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cower in a corner.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in a corner and whimpers softly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in a corner and whimpers softly.

<<20>>
```

</details>

### Step 567: `Socactor: cower self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in the corner afraid of his own shadow

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are afraid of your own shadow!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in the corner afraid of his own shadow

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in the corner afraid of his own shadow

<<20>>
```

</details>

### Step 568: `Socactor: cower socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in a corner, terrified that Socvictim will come after him.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cower away from Socvictim and his harsh words.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You scared poor Socactor!  Now his is cowering in a corner, afraid for his life.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cowers in a corner, terrified that Socvictim will come after him.

<<20>>
```

</details>

### Step 569: `Socactor: noogie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't noogie the AIR!  It has no head.

<<20>>
```

</details>

### Step 570: `Socactor: noogie self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs his OWN head and creates a static charge... *ZAP*

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You rub your head and create a static charge...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs his OWN head and creates a static charge... *ZAP*

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rubs his OWN head and creates a static charge... *ZAP*

<<20>>
```

</details>

### Step 571: `Socactor: noogie socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs Socvictim in a head lock and NOOGIES him... ARGH!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grab Socvictim, get him in a head lock and NOOGIE him!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Oh NO, Socactor grabs you, throws you in a head lock and NOOGIES you!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs Socvictim in a head lock and NOOGIES him... ARGH!!!

<<20>>
```

</details>

### Step 572: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 56, port 56.
RNG trace: 74 draws in 74 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 573: `Harnessimp: rngseed 1220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1220.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 574: `Socactor: yeehaw`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor bounces up and down screaming *YEEEEEEHAAAAAAW!*

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mount your pony(?) and shout YEEEEEEEHAAAAAAAW!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces up and down screaming *YEEEEEEHAAAAAAW!*

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bounces up and down screaming *YEEEEEEHAAAAAAW!*

<<20>>
```

</details>

### Step 575: `Socactor: yeehaw self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 576: `Socactor: yeehaw socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 577: `Socactor: pissed`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is PISSED so watch out!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are PISSED!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is PISSED so watch out!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is PISSED so watch out!

<<20>>
```

</details>

### Step 578: `Socactor: pissed self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is so pissed at himself.  How could he be so stupid???

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are PISSED at yourself!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is so pissed at himself.  How could he be so stupid???

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is so pissed at himself.  How could he be so stupid???

<<20>>
```

</details>

### Step 579: `Socactor: pissed socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at Socactor.... Socactor is SOOO PISSED at him!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You turn a stoney gaze toward Socvictim... you are SOOO pissed at Socvictim!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is pissed at you now... What do you think he'll DO?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at Socactor.... Socactor is SOOO PISSED at him!

<<20>>
```

</details>

### Step 580: `Socactor: passout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is OBVIOUSLY intoxicated... he burps loudly and passes out!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You belch and pass out.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is OBVIOUSLY intoxicated... he burps loudly and passes out!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is OBVIOUSLY intoxicated... he burps loudly and passes out!

<<20>>
```

</details>

### Step 581: `Socactor: passout self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 582: `Socactor: passout socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 583: `Socactor: adjust`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around slyly, smiles, then reaches down and "adjusts" himself...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look around, make sure nobody is watching, and you adjust your "Tool."

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around slyly, smiles, then reaches down and "adjusts" himself...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around slyly, smiles, then reaches down and "adjusts" himself...

<<20>>
```

</details>

### Step 584: `Socactor: adjust self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 585: `Socactor: adjust socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 586: `Socactor: scratch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches down and scratches himself...  Now he looks VERY happy.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You scratch yourself contentedly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches down and scratches himself...  Now he looks VERY happy.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches down and scratches himself...  Now he looks VERY happy.

<<20>>
```

</details>

### Step 587: `Socactor: scratch self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 588: `Socactor: scratch socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 589: `Socactor: meditate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rests and begins to meditate... he chants softly to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You assume a very comfortable position and begin to meditate.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rests and begins to meditate... he chants softly to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rests and begins to meditate... he chants softly to himself.

<<20>>
```

</details>

### Step 590: `Socactor: meditate self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 591: `Socactor: meditate socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 592: `Socactor: bkiss`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows kisses at no one in particular.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You blow kisses to the air.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows kisses at no one in particular.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows kisses at no one in particular.

<<20>>
```

</details>

### Step 593: `Socactor: bkiss self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows a kiss to himself, obviously very in love.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You blow a kiss to yourself... isn't the world beautiful?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows a kiss to himself, obviously very in love.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows a kiss to himself, obviously very in love.

<<20>>
```

</details>

### Step 594: `Socactor: bkiss socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows a kiss at Socvictim ... isn't he so CUTE?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You blow a kiss at Socvictim and wonder if he will catch it.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows a kiss at you and hopes you'll blow one back at him.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blows a kiss at Socvictim ... isn't he so CUTE?

<<20>>
```

</details>

### Step 595: `Socactor: beer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts to juggle a six-pack of beer.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pull out a six-pack.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts to juggle a six-pack of beer.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts to juggle a six-pack of beer.

<<20>>
```

</details>

### Step 596: `Socactor: beer self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pops the top off a bottle of beer and downs it in one gulp.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pop off the top and down a beer.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pops the top off a bottle of beer and downs it in one gulp.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pops the top off a bottle of beer and downs it in one gulp.

<<20>>
```

</details>

### Step 597: `Socactor: beer socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses a bottle of beer at Socvictim ... let's just hope he'll catch it!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You toss a bottle of beer at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tossed you a bottle of beer... I think he wants something...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor tosses a bottle of beer at Socvictim ... let's just hope he'll catch it!

<<20>>
```

</details>

### Step 598: `Socactor: bcatch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches out and grabs the bottle of beer tossed to him.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You reach out and rescue the bottle from its flight.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches out and grabs the bottle of beer tossed to him.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor reaches out and grabs the bottle of beer tossed to him.

<<20>>
```

</details>

### Step 599: `Socactor: bcatch self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 600: `Socactor: bcatch socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 601: `Socactor: claw`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clenches his fists until blood drips from them...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tighten your hands into a fist.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clenches his fists until blood drips from them...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clenches his fists until blood drips from them...

<<20>>
```

</details>

### Step 602: `Socactor: claw self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips himself to shreds with his fingernails!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You claw yourself to shreds!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips himself to shreds with his fingernails!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips himself to shreds with his fingernails!

<<20>>
```

</details>

### Step 603: `Socactor: claw socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buries his nails in Socvictim's eyes ... OH GOD, THE BLOOD!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You claw his eyes out... GROSS!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buries his nails in your eyes and you are blinded by your own blood!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buries his nails in Socvictim's eyes ... OH GOD, THE BLOOD!

<<20>>
```

</details>

### Step 604: `Socactor: rose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Who would you like to give it to?

<<20>>
```

</details>

### Step 605: `Socactor: rose self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives himself a rose, dont you feel sorry for him?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You give yourself a rose and feel a little sad...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives himself a rose, dont you feel sorry for him?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives himself a rose, dont you feel sorry for him?

<<20>>
```

</details>

### Step 606: `Socactor: rose socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hands Socvictim a beautiful rose.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You give him a pretty rose.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hands you a beautiful ---'---,--{@

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hands Socvictim a beautiful rose.

<<20>>
```

</details>

### Step 607: `Socactor: laces`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Whose laces?

<<20>>
```

</details>

### Step 608: `Socactor: laces self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cleverly ties his own shoelaces together, tries to walk, and sprawls flat on the floor.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You tie your own shoelaces together, try to walk, and promptly fall.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cleverly ties his own shoelaces together, tries to walk, and sprawls flat on the floor.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cleverly ties his own shoelaces together, tries to walk, and sprawls flat on the floor.

<<20>>
```

</details>

### Step 609: `Socactor: laces socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sneaks up to Socvictim and ties his shoelaces together.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
With the greatest of stealth, you tie his shoelaces together.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

You try to take a step, and you hit the world facedown!  Someone must have tied your shoelaces together!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sneaks up to Socvictim and ties his shoelaces together.

<<20>>
```

</details>

### Step 610: `Socactor: tag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor casts about for someone to tag.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Tag whom?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor casts about for someone to tag.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor casts about for someone to tag.

<<20>>
```

</details>

### Step 611: `Socactor: tag self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Unable to catch anyone else, Socactor tags himself.  Are you impressed?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Unable to catch anyone else, you do the intelligent thing and tag yourself. You're still IT!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Unable to catch anyone else, Socactor tags himself.  Are you impressed?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Unable to catch anyone else, Socactor tags himself.  Are you impressed?

<<20>>
```

</details>

### Step 612: `Socactor: tag socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dives from the shadows and TAGS Socvictim.  Socvictim IS IT!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
>From nowhere, you pounce on Socvictim and TAG him remorselessly!  BWAHAHA!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pounces on you and >>> TAGS <<< you!  You're IT!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor dives from the shadows and TAGS Socvictim.  Socvictim IS IT!

<<20>>
```

</details>

### Step 613: `Socactor: tank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor offers to tank!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You boldly offer to tank for your everyone else.  Are you sure you know what you're getting into?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor offers to tank!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor offers to tank!

<<20>>
```

</details>

### Step 614: `Socactor: tank self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

In dazzling chivalry, Socactor offers to tank-- for himself!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
No one will tank for you, eh?!? WELL, YOU'LL SHOW THEM!  (right?)

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

In dazzling chivalry, Socactor offers to tank-- for himself!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

In dazzling chivalry, Socactor offers to tank-- for himself!

<<20>>
```

</details>

### Step 615: `Socactor: tank socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor offers to tank for Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You offer to tank for Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor offers to tank for you!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor offers to tank for Socvictim.

<<20>>
```

</details>

### Step 616: `Socactor: starve`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is withering before your eyes!  Starvation!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You show your prominent ribs and hope that someone will take pity.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is withering before your eyes!  Starvation!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is withering before your eyes!  Starvation!

<<20>>
```

</details>

### Step 617: `Socactor: starve self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 618: `Socactor: starve socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs Socvictim for food.  One would think that magic would have cured hunger by now...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You throw yourself upon his mercy, begging for food.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is starving before your eyes!  Could you spare some food, please?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor begs Socvictim for food.  One would think that magic would have cured hunger by now...

<<20>>
```

</details>

### Step 619: `Socactor: aargh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and howls in profound frustration!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
AAAAAARRRRRRGGGGGGHHHHHH!!!!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and howls in profound frustration!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and howls in profound frustration!

<<20>>
```

</details>

### Step 620: `Socactor: aargh self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams in frustration at his own stupidity!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You scream in frustration at your own stupidity!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams in frustration at his own stupidity!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams in frustration at his own stupidity!

<<20>>
```

</details>

### Step 621: `Socactor: aargh socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls in frustration, and leaps for Socvictim, trying to throttle him!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You scream your frustration and grab for his throat with both hands!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs for your throat with two hands, howling in frustration!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor howls in frustration, and leaps for Socvictim, trying to throttle him!

<<20>>
```

</details>

### Step 622: `Socactor: homework`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks stricken.  Could he have blown off some important homework?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Your suddenly remember that you have to defend your thesis today...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks stricken.  Could he have blown off some important homework?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks stricken.  Could he have blown off some important homework?

<<20>>
```

</details>

### Step 623: `Socactor: homework self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 624: `Socactor: homework socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 625: `Socactor: puff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor says, "Did you know that I'm written in C?"

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mimic Puff at her most annoying.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor says, "Did you know that I'm written in C?"

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor says, "Did you know that I'm written in C?"

<<20>>
```

</details>

### Step 626: `Socactor: puff self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 627: `Socactor: puff socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 628: `Socactor: yae`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs, burdened with Yet Another Eeediot.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sigh, burdened with Yet Another Eeediot.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs, burdened with Yet Another Eeediot.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sighs, burdened with Yet Another Eeediot.

<<20>>
```

</details>

### Step 629: `Socactor: yae self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks himself, HARD, and curses himself for the Eeediot he is!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bonk yourself for the Eeediot you are!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks himself, HARD, and curses himself for the Eeediot he is!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bonks himself, HARD, and curses himself for the Eeediot he is!

<<20>>
```

</details>

### Step 630: `Socactor: yae socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clearly believes that Socvictim is an Eeediot!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
There's Yet Another Eeediot in the room, and you're looking right at him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares at you, obviously not impressed with your intelligence.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor clearly believes that Socvictim is an Eeediot!

<<20>>
```

</details>

### Step 631: `Socactor: lightbulb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

A light bulb appears above Socactor's head!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
*Ding!*  Inspiration!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

A light bulb appears above Socactor's head!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

A light bulb appears above Socactor's head!

<<20>>
```

</details>

### Step 632: `Socactor: lightbulb self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 633: `Socactor: lightbulb socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 634: `Harnessimp: rngstat`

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

### Step 635: `Harnessimp: rngseed 1221`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1221.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 636: `Socactor: voodoo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor looks hostile for a moment.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Bad juju like this has to be directed at a person.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks hostile for a moment.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks hostile for a moment.

<<20>>
```

</details>

### Step 637: `Socactor: voodoo self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor jabs a pin into his own voodoo doll, and twitches in agony!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stab a pin into your own voodoo doll!  Agony!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor jabs a pin into his own voodoo doll, and twitches in agony!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor jabs a pin into his own voodoo doll, and twitches in agony!

<<20>>
```

</details>

### Step 638: `Socactor: voodoo socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares balefully at Socvictim while stabbing a pin into a voodoo doll.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stare daggers at Socvictim, jabbing pins into his effigy.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Your heart lurches in your chest, and fiery pain stabs through your skull!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares balefully at Socvictim while stabbing a pin into a voodoo doll.

<<20>>
```

</details>

### Step 639: `Socactor: ogg`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Ogg who?

<<20>>
```

</details>

### Step 640: `Socactor: ogg self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor almost oggs himself, but wisely reconsiders.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
If you do that, the universe will explode.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor almost oggs himself, but wisely reconsiders.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor almost oggs himself, but wisely reconsiders.

<<20>>
```

</details>

### Step 641: `Socactor: ogg socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor oggs Socvictim's head with photon torpedos!  Socvictim reels.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Engage!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor oggs your head with photon torpedos!  You are reeling.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor oggs Socvictim's head with photon torpedos!  Socvictim reels.

<<20>>
```

</details>

### Step 642: `Socactor: confused`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks slowly...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Your confusion is showing.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks slowly...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks slowly...

<<20>>
```

</details>

### Step 643: `Socactor: confused self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 644: `Socactor: confused socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks slowly.  Maybe Socvictim left a word out of his sentence...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You blink slowly, trying to decipher his comment.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks slowly.  Maybe you left a word out of your sentence?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor blinks slowly.  Maybe Socvictim left a word out of his sentence...

<<20>>
```

</details>

### Step 645: `Socactor: beam`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams broadly at nothing in particular.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You beam delightedly at nothing in particular.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams broadly at nothing in particular.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams broadly at nothing in particular.

<<20>>
```

</details>

### Step 646: `Socactor: beam self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams at himself, obviously pleased.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Well, aren't you special?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams at himself, obviously pleased.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor beams at himself, obviously pleased.

<<20>>
```

</details>

### Step 647: `Socactor: beam socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor must like Socvictim a great deal to beam at him so broadly!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You dazzle Socvictim with your smile.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor must like you a great deal to beam at you so broadly!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor must like Socvictim a great deal to beam at him so broadly!

<<20>>
```

</details>

### Step 648: `Socactor: bite`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares around, muttering "Bite me..." under his breath.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You glare around, muttering "Bite me..." under your breath.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares around, muttering "Bite me..." under his breath.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor glares around, muttering "Bite me..." under his breath.

<<20>>
```

</details>

### Step 649: `Socactor: bite self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites his knuckle in anguish...the tragedy!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bite your knuckle in anguish.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites his knuckle in anguish...the tragedy!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites his knuckle in anguish...the tragedy!

<<20>>
```

</details>

### Step 650: `Socactor: bite socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites Socvictim on the neck!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bite Socvictim on the neck.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites you on the neck.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites Socvictim on the neck!

<<20>>
```

</details>

### Step 651: `Socactor: discodance`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor discos wildly!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Groovy!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor discos wildly!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor discos wildly!

<<20>>
```

</details>

### Step 652: `Socactor: discodance self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 653: `Socactor: discodance socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs Socvictim and does him best Travolta!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grab Socvictim and disco wildly!  Groovy!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs you and does him best Travolta!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs Socvictim and does him best Travolta!

<<20>>
```

</details>

### Step 654: `Socactor: scuff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scuffs his foot in the dirt, looking very sheepish.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You scuff your foot sheepishly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scuffs his foot in the dirt, looking very sheepish.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scuffs his foot in the dirt, looking very sheepish.

<<20>>
```

</details>

### Step 655: `Socactor: scuff self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 656: `Socactor: scuff socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scuffs his foot and shyly avoids Socvictim's gaze.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You scuff your foot, avoiding Socvictim's gaze.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scuffs his foot and shyly avoids your gaze.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor scuffs his foot and shyly avoids Socvictim's gaze.

<<20>>
```

</details>

### Step 657: `Socactor: whap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Whap who?

<<20>>
```

</details>

### Step 658: `Socactor: whap self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Biff!  Socactor whaps himself upside the head!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Ow! You give yourself a resounding whap upside the head.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Biff!  Socactor whaps himself upside the head!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Biff!  Socactor whaps himself upside the head!

<<20>>
```

</details>

### Step 659: `Socactor: whap socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

With a resounding WHAP!, Socactor reprimands Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whap Socvictim upside the head!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

HEY!  Socactor whaps you upside the head!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

With a resounding WHAP!, Socactor reprimands Socvictim.

<<20>>
```

</details>

### Step 660: `Socactor: lag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is   m o v i n g      v  e    ry  sl  o w   l   y ...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Yes, yes.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is   m o v i n g      v  e    ry  sl  o w   l   y ...

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor is   m o v i n g      v  e    ry  sl  o w   l   y ...

<<20>>
```

</details>

### Step 661: `Socactor: lag self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 662: `Socactor: lag socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 663: `Socactor: chortle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles mischievously.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Heh.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles mischievously.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles mischievously.

<<20>>
```

</details>

### Step 664: `Socactor: chortle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles at his own joke.  Don't bother.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You chortle at your own joke.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles at his own joke.  Don't bother.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles at his own joke.  Don't bother.

<<20>>
```

</details>

### Step 665: `Socactor: chortle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles mischievously at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You chortle mischievously at Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles mischievously at you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chortles mischievously at Socvictim.

<<20>>
```

</details>

### Step 666: `Socactor: zerbert`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Gotta zerbert SOMEBODY.

<<20>>
```

</details>

### Step 667: `Socactor: zerbert self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around furtively, and then bends over and blows loudly into his own navel!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Careful, people are staring...

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around furtively, and then bends over and blows loudly into his own navel!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks around furtively, and then bends over and blows loudly into his own navel!

<<20>>
```

</details>

### Step 668: `Socactor: zerbert socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lifts Socvictim's shirt and blows loudly into his navel!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You lift Socvictim's shirt and blow loudly into his navel!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Yeek!  Socactor lifts your shirt and blows loudly into your navel!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lifts Socvictim's shirt and blows loudly into his navel!

<<20>>
```

</details>

### Step 669: `Socactor: twitch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twitches nervously.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You twitch nervously.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twitches nervously.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor twitches nervously.

<<20>>
```

</details>

### Step 670: `Socactor: twitch self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 671: `Socactor: twitch socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim must really be getting to Socactor...

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You twitch involuntarily at Socvictim's presence.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor notices you and twitches.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim must really be getting to Socactor...

<<20>>
```

</details>

### Step 672: `Socactor: leer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers about, leering like a filthy pervert!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You peer around the room, leering like the pervert you are!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers about, leering like a filthy pervert!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor peers about, leering like a filthy pervert!

<<20>>
```

</details>

### Step 673: `Socactor: leer self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor leers at himself shamelessly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Desperation has reached new heights, hasn't it?

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor leers at himself shamelessly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor leers at himself shamelessly.

<<20>>
```

</details>

### Step 674: `Socactor: leer socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor eyes Socvictim up and down, leering like a filthy pervert!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You leer at Socvictim like the pervert you are.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor eyes you up and down, leering like a filthy pervert!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor eyes Socvictim up and down, leering like a filthy pervert!

<<20>>
```

</details>

### Step 675: `Socactor: polite`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a polite little chuckle.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a polite little chuckle.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a polite little chuckle.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a polite little chuckle.

<<20>>
```

</details>

### Step 676: `Socactor: polite self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at his own joke, since none of you would.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You chuckle at your own joke, since no one else would.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at his own joke, since none of you would.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor chuckles at his own joke, since none of you would.

<<20>>
```

</details>

### Step 677: `Socactor: polite socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a polite little chuckle to Socvictim's joke.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You indicate your underappreciation of his joke.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a politle but unappreciative chuckle to your joke.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gives a polite little chuckle to Socvictim's joke.

<<20>>
```

</details>

### Step 678: `Socactor: mischievous`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously at a nasty idea.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mischievous smile at the trouble you have in mind.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously at a nasty idea.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously at a nasty idea.

<<20>>
```

</details>

### Step 679: `Socactor: mischievous self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously to himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin mischievously to yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously to himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously to himself.

<<20>>
```

</details>

### Step 680: `Socactor: mischievous socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously at Socvictim.  him must be thinking something evil.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin mischievously at him, thinking an evil thought.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously at you.  You inch toward the door.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins mischievously at Socvictim.  him must be thinking something evil.

<<20>>
```

</details>

### Step 681: `Socactor: accept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor graciously accepts the proferred apology.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You accept the proferred apology graciously.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor graciously accepts the proferred apology.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor graciously accepts the proferred apology.

<<20>>
```

</details>

### Step 682: `Socactor: accept self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 683: `Socactor: accept socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 684: `Socactor: anticipate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor murmurs 'Ssssssooonnnn, my pressssscioussss...'

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You murmur 'Sssssoonnn, my presssssciousssss...'

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor murmurs 'Ssssssooonnnn, my pressssscioussss...'

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor murmurs 'Ssssssooonnnn, my pressssscioussss...'

<<20>>
```

</details>

### Step 685: `Socactor: anticipate self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 686: `Socactor: anticipate socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 687: `Socactor: shudder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shudders at the horror and represses tears.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You shudder at the horror and repress tears.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shudders at the horror and represses tears.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor shudders at the horror and represses tears.

<<20>>
```

</details>

### Step 688: `Socactor: shudder self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 689: `Socactor: shudder socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 690: `Socactor: powertrip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor writhes, screaming 'The PPppppPOOOOoooWWWwwwErrRRR!'

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You scream 'The PPppppPOOOOoooWWWwwwErrRRR!' and writhe.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor writhes, screaming 'The PPppppPOOOOoooWWWwwwErrRRR!'

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor writhes, screaming 'The PPppppPOOOOoooWWWwwwErrRRR!'

<<20>>
```

</details>

### Step 691: `Socactor: powertrip self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 692: `Socactor: powertrip socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 693: `Socactor: mull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mulls over the idea at hand.  Please be patient.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You mull over the idea at hand, asking for patience.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mulls over the idea at hand.  Please be patient.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor mulls over the idea at hand.  Please be patient.

<<20>>
```

</details>

### Step 694: `Socactor: mull self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 695: `Socactor: mull socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 696: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 75, port 75.
RNG trace: 75 draws in 72 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 697: `Harnessimp: rngseed 1222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1222.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 698: `Socactor: wait`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor waits patiently.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wait patiently.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waits patiently.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor waits patiently.

<<20>>
```

</details>

### Step 699: `Socactor: wait self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 700: `Socactor: wait socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 701: `Socactor: bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bats his long, dark lashes and smiles innocently.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bat your long, dark lashes and smile innocently.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bats his long, dark lashes and smiles innocently.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bats his long, dark lashes and smiles innocently.

<<20>>
```

</details>

### Step 702: `Socactor: bat self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 703: `Socactor: bat socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 704: `Socactor: sage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods sagely.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nod sagely.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods sagely.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods sagely.

<<20>>
```

</details>

### Step 705: `Socactor: sage self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 706: `Socactor: sage socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 707: `Socactor: contemplate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites his lip contemplatively.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You bite your lip contemplatively.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites his lip contemplatively.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor bites his lip contemplatively.

<<20>>
```

</details>

### Step 708: `Socactor: contemplate self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 709: `Socactor: contemplate socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 710: `Socactor: agree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor agrees absolutely.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You agree absolutely.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor agrees absolutely.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor agrees absolutely.

<<20>>
```

</details>

### Step 711: `Socactor: agree self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor finds himself the most agreeable being alive.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You find yourself most agreeable.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor finds himself the most agreeable being alive.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor finds himself the most agreeable being alive.

<<20>>
```

</details>

### Step 712: `Socactor: agree socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods in enthusiastic agreement with Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You nod in enthusiastic agreement with Socvictim.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods in enthusiastic agreement with you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor nods in enthusiastic agreement with Socvictim.

<<20>>
```

</details>

### Step 713: `Socactor: toast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his glass of champagne in a toast.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise a glass of champagne in a toast.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his glass of champagne in a toast.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor raises his glass of champagne in a toast.

<<20>>
```

</details>

### Step 714: `Socactor: toast self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly and toasts himself.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin evilly and toast yourself.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly and toasts himself.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly and toasts himself.

<<20>>
```

</details>

### Step 715: `Socactor: toast socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor silently toasts Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You raise your glass of champagne to his.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor silently toasts you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor silently toasts Socvictim.

<<20>>
```

</details>

### Step 716: `Socactor: conspire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks conspiratorily, waiting for the countersign.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wink conspiratorily, waiting for the countersign.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks conspiratorily, waiting for the countersign.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks conspiratorily, waiting for the countersign.

<<20>>
```

</details>

### Step 717: `Socactor: conspire self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
#␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>
Socactor is paranoid enough to distrust even himself.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 717.1 (changed) allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171). @@
-#␠
+Socactor is paranoid enough to distrust even himself.
```

#### Socactor

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Socactor is paranoid enough to distrust even himself.␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>Even you conspire against yourself.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 717.2 (changed) allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171). @@
-Socactor is paranoid enough to distrust even himself.␠
+Even you conspire against yourself.
```

#### Socvictim

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
#␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>
Socactor is paranoid enough to distrust even himself.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 717.3 (changed) allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171). @@
-#␠
+Socactor is paranoid enough to distrust even himself.
```

#### Socwatcher

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
#␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>
Socactor is paranoid enough to distrust even himself.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 717.4 (changed) allowed: PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171). @@
-#␠
+Socactor is paranoid enough to distrust even himself.
```

### Step 718: `Socactor: conspire socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks conspiratorily at Socvictim.  You wonder what this can mean.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You induct his into your private conspiracy with a wink.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor inducts you into him private conspiracy with a wink.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor winks conspiratorily at Socvictim.  You wonder what this can mean.

<<20>>
```

</details>

### Step 719: `Socactor: support`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fully supports the plan.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You fully support the plan.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fully supports the plan.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor fully supports the plan.

<<20>>
```

</details>

### Step 720: `Socactor: support self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself sadly.  Perhaps you could help?

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hug yourself sadly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself sadly.  Perhaps you could help?

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs himself sadly.  Perhaps you could help?

<<20>>
```

</details>

### Step 721: `Socactor: support socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs Socvictim supportively and smiles.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hug him supportively and smile.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs you supportively and smiles.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hugs Socvictim supportively and smiles.

<<20>>
```

</details>

### Step 722: `Socactor: pound`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes vague pounding motions with him fist at the thought.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You make vague pounding motions with your fist at the thought.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes vague pounding motions with him fist at the thought.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor makes vague pounding motions with him fist at the thought.

<<20>>
```

</details>

### Step 723: `Socactor: pound self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 724: `Socactor: pound socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pounds Socvictim into a bloody mass.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pound him into a bloody mass.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pounds you into a bloody mass.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pounds Socvictim into a bloody mass.

<<20>>
```

</details>

### Step 725: `Socactor: wrist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor holds out a wrist for a slap.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold out out a wrist for a slap.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor holds out a wrist for a slap.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor holds out a wrist for a slap.

<<20>>
```

</details>

### Step 726: `Socactor: wrist self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps him own wrist.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You slap your own wrist.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps him own wrist.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps him own wrist.

<<20>>
```

</details>

### Step 727: `Socactor: wrist socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps Socvictim's wrist sharply.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You slaps him wrist sharply.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps your wrist sharply.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor slaps Socvictim's wrist sharply.

<<20>>
```

</details>

### Step 728: `Socactor: romeo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights up a Romeo y Julietta cigar and puffs contentedly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You light up a Romeo y Julietta cigar and puff contentedly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights up a Romeo y Julietta cigar and puffs contentedly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights up a Romeo y Julietta cigar and puffs contentedly.

<<20>>
```

</details>

### Step 729: `Socactor: romeo self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 730: `Socactor: romeo socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 731: `Socactor: camel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pretends to be a camel.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You pretend you are a camel.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pretends to be a camel.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pretends to be a camel.

<<20>>
```

</details>

### Step 732: `Socactor: camel self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights a Camel cigarette and inhales sharply.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You light a Camel cigarette and inhale sharply.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights a Camel cigarette and inhales sharply.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights a Camel cigarette and inhales sharply.

<<20>>
```

</details>

### Step 733: `Socactor: camel socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights a Camel cigarette for Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You light a Camel cigarette for him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights a Camel cigarette for you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor lights a Camel cigarette for Socvictim.

<<20>>
```

</details>

### Step 734: `Socactor: whip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cracks a bullwhip menacingly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You crack your bullwhip menacingly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cracks a bullwhip menacingly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cracks a bullwhip menacingly.

<<20>>
```

</details>

### Step 735: `Socactor: whip self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whips himself into a frenzy.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You whip yourself into a frenzy.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whips himself into a frenzy.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor whips himself into a frenzy.

<<20>>
```

</details>

### Step 736: `Socactor: whip socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flicks his whip across Socvictim's bare back.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You flick your whip across him bare back.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flicks a whip across your back... the pain.. the pleasure..

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor flicks his whip across Socvictim's bare back.

<<20>>
```

</details>

### Step 737: `Socactor: cramp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps and clutches him abdomen in agony.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You gasp and clutch your abdomen, wheezing with the pain.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps and clutches him abdomen in agony.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor gasps and clutches him abdomen in agony.

<<20>>
```

</details>

### Step 738: `Socactor: cramp self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 739: `Socactor: cramp socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hammerlocks Socvictim, screaming, "AAAAARRRRRGH!! I HAVE A CRAMP!!!".

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hammerlock him, screaming, "AAAAARRRRRGH!! I HAVE A CRAMP!!!"

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hammerlocks you, screaming "AAAAARRRRRGH!! I HAVE A CRAMP!!!"

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor hammerlocks Socvictim, screaming, "AAAAARRRRRGH!! I HAVE A CRAMP!!!".

<<20>>
```

</details>

### Step 740: `Socactor: make`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor breathes heavily and wetly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You breathe heavily and wetly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor breathes heavily and wetly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor breathes heavily and wetly.

<<20>>
```

</details>

### Step 741: `Socactor: make self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 742: `Socactor: make socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor and Socvictim start steaming up the windows.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You steam up the windows with him.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor starts steaming up the windows with you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor and Socvictim start steaming up the windows.

<<20>>
```

</details>

### Step 743: `Socactor: sweep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at his empty arms and sighs.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look at your empty arms and sigh.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at his empty arms and sighs.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor looks at his empty arms and sighs.

<<20>>
```

</details>

### Step 744: `Socactor: sweep self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 745: `Socactor: sweep socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sweeps Socvictim into his arms and kisses him long and deeply.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You sweep him into your arms and kiss him long and deeply.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sweeps you into his arms and kisses you long and deeply.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sweeps Socvictim into his arms and kisses him long and deeply.

<<20>>
```

</details>

### Step 746: `Socactor: buff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buffs his nails on his cloak.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You buff your nails on your cloak.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buffs his nails on his cloak.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor buffs his nails on his cloak.

<<20>>
```

</details>

### Step 747: `Socactor: buff self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 748: `Socactor: buff socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 749: `Socactor: liver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor angrily for someone to disembowel.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You look angrily for someone to disembowel.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor angrily for someone to disembowel.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor angrily for someone to disembowel.

<<20>>
```

</details>

### Step 750: `Socactor: liver self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 751: `Socactor: liver socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips out Socvictim's liver and eats it.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You rip out his liver and eat it.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips out your liver and eats it.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor rips out Socvictim's liver and eats it.

<<20>>
```

</details>

### Step 752: `Socactor: wrestle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 753: `Socactor: wrestle self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wrestles with him conscience.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wrestle with your conscience.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wrestles with him conscience.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wrestles with him conscience.

<<20>>
```

</details>

### Step 754: `Socactor: wrestle socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wrestles Socvictim to the floor, pinning him there.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You wrestle him to the floor and pin him there.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wrestles you to the floor and pins you.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wrestles Socvictim to the floor, pinning him there.

<<20>>
```

</details>

### Step 755: `Socactor: tie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor toys suggestively with a pair of handcuffs.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You toy with a pair of handcuffs suggestively.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor toys suggestively with a pair of handcuffs.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor toys suggestively with a pair of handcuffs.

<<20>>
```

</details>

### Step 756: `Socactor: tie self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 757: `Socactor: tie socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs Socvictim and ties his to a four poster bed.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grab Socvictim and tie him to the bedposts.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs you and ties you securely to a four poster bed.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grabs Socvictim and ties his to a four poster bed.

<<20>>
```

</details>

### Step 758: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 70, port 70.
RNG trace: 70 draws in 70 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 759: `Harnessimp: rngseed 1223`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1223.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 760: `Socactor: tight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 761: `Socactor: tight self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 762: `Socactor: tight socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor holds Socvictim tightly in him arms.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold him tightly in your arms.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor holds you in him arms.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor holds Socvictim tightly in him arms.

<<20>>
```

</details>

### Step 763: `Socactor: fatality`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 764: `Socactor: fatality self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 765: `Socactor: fatality socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor intones, 'Socvictim wins.  Fatality.'

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You intone, 'Socvictim wins.  Fatality.'

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor intones, 'Socvictim wins.  Fatality.'

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor intones, 'Socvictim wins.  Fatality.'

<<20>>
```

</details>

### Step 766: `Socactor: yowl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yowls in frustration!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You yowl in frustration.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yowls in frustration!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor yowls in frustration!

<<20>>
```

</details>

### Step 767: `Socactor: yowl self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 768: `Socactor: yowl socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 769: `Socactor: silly`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor does the silly walk all around the room.  he *is* silly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You do the silly walk all around the room.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor does the silly walk all around the room.  he *is* silly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor does the silly walk all around the room.  he *is* silly.

<<20>>
```

</details>

### Step 770: `Socactor: silly self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 771: `Socactor: silly socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 772: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17, port 17.
RNG trace: 17 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 773: `Harnessimp: rngseed 1310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1310.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 774: `Socactor: smile nobodyhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 775: `Socactor: sm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smile happily.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

### Step 776: `Socactor: gi`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Give what to whom?

<<20>>
```

</details>

### Step 777: `Socactor: cac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and cackles with insane glee!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cackle gleefully.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and cackles with insane glee!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor throws back his head and cackles with insane glee!

<<20>>
```

</details>

### Step 778: `Socactor: sn`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<20>>
```

</details>

### Step 779: `Socactor: hu`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Hug who?

<<20>>
```

</details>

### Step 780: `Socactor: gr`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor's group:
[ 1 War] Socactor           20/  20 hp  100/ 100 mana  100/ 100 mv  1000 xp

<<20>>
```

</details>

### Step 781: `Socvictim: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim goes to sleep.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Socvictim goes to sleep.

<<20>>
```

</details>

#### Socvictim

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim goes to sleep.

<<20>>
```

</details>

### Step 782: `Socactor: poke socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes Socvictim in the ribs.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You poke him in the ribs.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor pokes Socvictim in the ribs.

<<20>>
```

</details>

### Step 783: `Socwatcher: smile socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socwatcher beams a smile at Socvictim.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
Socwatcher beams a smile at Socvictim.

<<20>>
```

</details>

#### Socwatcher

Same on both (3 lines).

<details><summary>output</summary>

```text
You smile at him.

<<20>>
```

</details>

### Step 784: `Socvictim: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim wakes and stands up.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim wakes and stands up.

<<20>>
```

</details>

#### Socvictim

Same on both (12 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Socwatcher the Swordpupil is here.
Socactor the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socvictim wakes and stands up.

<<20>>
```

</details>

### Step 785: `Socactor: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor goes to sleep.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor goes to sleep.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor goes to sleep.

<<20>>
```

</details>

### Step 786: `Socactor: smile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
In your dreams, or what?

<<20>>
```

</details>

### Step 787: `Socactor: snore`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snores loudly.

<<20>>
```

</details>

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snores loudly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor snores loudly.

<<20>>
```

</details>

### Step 788: `Socactor: snore socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 789: `Socactor: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wakes and stands up.

<<20>>
```

</details>

#### Socactor

Same on both (12 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Socwatcher the Swordpupil is here.
Socvictim the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wakes and stands up.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor wakes and stands up.

<<20>>
```

</details>

### Step 790: `Socactor: rest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sits down and rests.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You rest.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sits down and rests.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor sits down and rests.

<<20>>
```

</details>

### Step 791: `Socactor: grin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You grin evilly.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor grins evilly.

<<20>>
```

</details>

### Step 792: `Socactor: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stands up.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand up.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stands up.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor stands up.

<<20>>
```

</details>

### Step 793: `Harnessimp: noemote socactor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOEMOTE set.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't emote!

<<20>>
```

</details>

### Step 794: `Socactor: smile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are anti-social!

<<20>>
```

</details>

### Step 795: `Socactor: smile socvictim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You are anti-social!

<<20>>
```

</details>

### Step 796: `Harnessimp: noemote socactor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOEMOTE removed.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text

You can emote again.

<<20>>
```

</details>

### Step 797: `Socactor: smile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor smiles happily.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You smile happily.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor smiles happily.

<<20>>
```

</details>

### Step 798: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 41, port 41.
RNG trace: 41 draws in 41 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 799: `Harnessimp: rngseed 1410`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1410.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 800: `Harnessimp: load mob 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 801: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 1 draws in 4 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 802: `Harnessimp: rngseed 1510`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1510.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 803: `Socactor: gack monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor gacks expressively, shooting the monster a dismayed look.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
Appalled, you gack at the monster.
The monster slaps you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor gacks expressively, shooting the monster a dismayed look.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor gacks expressively, shooting the monster a dismayed look.
The monster slaps Socactor.

<<20>>
```

</details>

### Step 804: `Harnessimp: rngstat`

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

### Step 805: `Harnessimp: rngseed 1511`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1511.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 806: `Socactor: kiss monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor kisses the monster.
The monster kisses Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You kiss it.
The monster kisses you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor kisses the monster.
The monster kisses Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor kisses the monster.
The monster kisses Socactor.

<<20>>
```

</details>

### Step 807: `Harnessimp: rngstat`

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

### Step 808: `Harnessimp: rngseed 1512`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1512.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 809: `Socactor: bounce monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor bounces onto the monster's lap and wiggles about.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You bounce onto its lap and wiggle about.
The monster slaps you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor bounces onto the monster's lap and wiggles about.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor bounces onto the monster's lap and wiggles about.
The monster slaps Socactor.

<<20>>
```

</details>

### Step 810: `Harnessimp: rngstat`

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

### Step 811: `Harnessimp: rngseed 1513`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1513.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 812: `Socactor: smile monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor beams a smile at the monster.
The monster beams a smile at Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You smile at it.
The monster smiles at you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor beams a smile at the monster.
The monster beams a smile at Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor beams a smile at the monster.
The monster beams a smile at Socactor.

<<20>>
```

</details>

### Step 813: `Harnessimp: rngstat`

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

### Step 814: `Harnessimp: rngseed 1514`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1514.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 815: `Socactor: dance monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor sends the monster across the dancefloor.
The monster sends Socactor across the dancefloor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You lead it to the dancefloor.
The monster sends you across the dancefloor.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor sends the monster across the dancefloor.
The monster sends Socactor across the dancefloor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor sends the monster across the dancefloor.
The monster sends Socactor across the dancefloor.

<<20>>
```

</details>

### Step 816: `Harnessimp: rngstat`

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

### Step 817: `Harnessimp: rngseed 1515`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1515.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 818: `Socactor: cackle monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor cackles gleefully at the monster.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You cackle gleefully at the monster
The monster slaps you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor cackles gleefully at the monster.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor cackles gleefully at the monster.
The monster slaps Socactor.

<<20>>
```

</details>

### Step 819: `Harnessimp: rngstat`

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

### Step 820: `Harnessimp: rngseed 1516`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1516.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 821: `Socactor: laugh monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor laughs at the monster mercilessly.
The monster laughs at Socactor mercilessly.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You laugh at the monster mercilessly.
The monster laughs at you mercilessly.  Hmmmmph.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor laughs at the monster mercilessly.
The monster laughs at Socactor mercilessly.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor laughs at the monster mercilessly.
The monster laughs at Socactor mercilessly.

<<20>>
```

</details>

### Step 822: `Harnessimp: rngstat`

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

### Step 823: `Harnessimp: rngseed 1517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1517.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 824: `Socactor: giggle monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor giggles at the monster's actions.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You giggle in its presence.
The monster slaps you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor giggles at the monster's actions.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor giggles at the monster's actions.
The monster slaps Socactor.

<<20>>
```

</details>

### Step 825: `Harnessimp: rngstat`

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

### Step 826: `Harnessimp: rngseed 1518`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1518.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 827: `Socactor: shake monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor shakes the monster's hand.
The monster shakes Socactor's hand.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You shake its hand.
The monster shakes your hand.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor shakes the monster's hand.
The monster shakes Socactor's hand.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor shakes the monster's hand.
The monster shakes Socactor's hand.

<<20>>
```

</details>

### Step 828: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.
RNG trace: 21 draws in 21 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 829: `Harnessimp: rngseed 1519`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1519.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 830: `Socactor: puke monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor pukes on the monster.
The monster pukes on Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You puke on it.
The monster spews vomit and pukes all over your clothing!

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor pukes on the monster.
The monster pukes on Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor pukes on the monster.
The monster pukes on Socactor.

<<20>>
```

</details>

### Step 831: `Harnessimp: rngstat`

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

### Step 832: `Harnessimp: rngseed 1520`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1520.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 833: `Socactor: growl monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor growls at the monster.  Better leave the room before the fighting starts.
The monster growls at Socactor.  Better leave the room before the fighting starts.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
Grrrrrrrrrr....take that, the monster!!!
The monster growls at you.  Hey, two can play it that way!

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor growls at the monster.  Better leave the room before the fighting starts.
The monster growls at Socactor.  Better leave the room before the fighting starts.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor growls at the monster.  Better leave the room before the fighting starts.
The monster growls at Socactor.  Better leave the room before the fighting starts.

<<20>>
```

</details>

### Step 834: `Harnessimp: rngstat`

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

### Step 835: `Harnessimp: rngseed 1521`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1521.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 836: `Socactor: scream monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor screams loudly at the monster.  Better leave before Socactor blames you, too!!!

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
ARRRRRRRRRRGH!!!!!  Yes, it MUST have been its fault!!!

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly at the monster.  Better leave before Socactor blames you, too!!!

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor screams loudly at the monster.  Better leave before Socactor blames you, too!!!

<<20>>
```

</details>

### Step 837: `Harnessimp: rngstat`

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

### Step 838: `Harnessimp: rngseed 1522`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1522.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 839: `Socactor: comfort monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor comforts the monster.
The monster comforts Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You comfort it.
The monster comforts you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor comforts the monster.
The monster comforts Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor comforts the monster.
The monster comforts Socactor.

<<20>>
```

</details>

### Step 840: `Harnessimp: rngstat`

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

### Step 841: `Harnessimp: rngseed 1523`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1523.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 842: `Socactor: sigh monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor sighs at the sight of the monster.
The monster sighs at the sight of Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You sigh as you think of it.
The monster sighs as it thinks of you.  Touching, huh?

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor sighs at the sight of the monster.
The monster sighs at the sight of Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor sighs at the sight of the monster.
The monster sighs at the sight of Socactor.

<<20>>
```

</details>

### Step 843: `Harnessimp: rngstat`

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

### Step 844: `Harnessimp: rngseed 1524`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1524.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 845: `Socactor: sulk monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Socactor

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 846: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17, port 17.
RNG trace: 17 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 847: `Harnessimp: rngseed 1525`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1525.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 848: `Socactor: hug monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor hugs the monster.
The monster hugs Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You hug it.
The monster hugs you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor hugs the monster.
The monster hugs Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor hugs the monster.
The monster hugs Socactor.

<<20>>
```

</details>

### Step 849: `Harnessimp: rngstat`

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

### Step 850: `Harnessimp: rngseed 1526`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1526.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 851: `Socactor: snuggle monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor snuggles up to the monster.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You snuggle it.
The monster slaps you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor snuggles up to the monster.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor snuggles up to the monster.
The monster slaps Socactor.

<<20>>
```

</details>

### Step 852: `Harnessimp: rngstat`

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

### Step 853: `Harnessimp: rngseed 1527`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1527.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 854: `Socactor: cuddle monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Socactor cuddles the monster.

<<20>>
```

</details>

#### Socactor

Same on both (3 lines).

<details><summary>output</summary>

```text
You cuddle it.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles the monster.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Socactor cuddles the monster.

<<20>>
```

</details>

### Step 855: `Harnessimp: rngstat`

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

### Step 856: `Harnessimp: rngseed 1528`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1528.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 857: `Socactor: nuzzle monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor softly nuzzles the monster's neck.
The monster softly nuzzles Socactor's neck.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You nuzzle its neck softly.
The monster softly nuzzles your neck.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor softly nuzzles the monster's neck.
The monster softly nuzzles Socactor's neck.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor softly nuzzles the monster's neck.
The monster softly nuzzles Socactor's neck.

<<20>>
```

</details>

### Step 858: `Harnessimp: rngstat`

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

### Step 859: `Harnessimp: rngseed 1529`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1529.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 860: `Socactor: cry monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Socactor cries on the monster's shoulder.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text
You cry on its shoulder.
The monster slaps you.

<<20>>
```

</details>

#### Socvictim

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor cries on the monster's shoulder.
The monster slaps Socactor.

<<20>>
```

</details>

#### Socwatcher

Same on both (5 lines).

<details><summary>output</summary>

```text

Socactor cries on the monster's shoulder.
The monster slaps Socactor.

<<20>>
```

</details>

### Step 861: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19, port 19.
RNG trace: 19 draws in 19 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 862: `Harnessimp: purge monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Socactor

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the monster.

<<20>>
```

</details>

#### Socvictim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the monster.

<<20>>
```

</details>

#### Socwatcher

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the monster.

<<20>>
```

</details>

### Step 863: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19, port 19.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 864: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 79 draws in 80 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
