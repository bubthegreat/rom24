# Differential run: `communication`

| | |
|---|---|
| Scenario | `communication` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git f839b4d |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 23 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12, 14, 83 |
| Steps | 244, 420 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1220 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Talker | 13 / 13 |  | telnet |
| 9 | Talker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Hearer | 13 / 13 |  | telnet |
| 11 | Hearer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Nearby | 13 / 13 |  | telnet |
| 13 | Nearby: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | login Farer | 13 / 13 |  | telnet |
| 15 | Farer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Nearby: north | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Farer: down | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Talker: channels | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: channels | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 75 / 75 | same |
| 21 | Harnessimp: rngseed 1221 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Talker: say Hello there, everyone. | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Talker: say | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Talker: 'Quick hello. | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Talker: say [Hello] {Rred{x ]] [[x [* | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Talker: emote waves happily. | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Talker: ,grins. | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Talker: emote | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Talker: pmote smiles at Hearer. | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Talker: pmote takes Hearer's hat. | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Talker: pmote waves to Hearers, then Hearer's friend, then hearer. | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Talker: pmote | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: say I am here too. | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Hearer: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Talker: say Anyone awake? | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Talker: emote taps a foot. | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Hearer: wake | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 83 / 83 | same |
| 39 | Harnessimp: rngseed 1222 | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Talker: tell hearer Hi Hearer. | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Hearer: reply Hi back. | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Talker: tell farer You are far away. | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Farer: reply Yes I am. | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Talker: tell hearer | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Talker: tell | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Talker: tell nobodyhere hi | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Nearby: reply hi | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Hearer: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Talker: tell hearer Wake up. | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: tell hearer The imp tells a sleeper. | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Hearer: reply Zzz. | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Hearer: wake | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Hearer: tell talker Over to you. | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Talker: reply Got it. | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 351 / 351 | same |
| 56 | Harnessimp: rngseed 1223 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Hearer: deaf | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Talker: tell hearer Are you deaf? | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Hearer: tell talker I am deaf. | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: tell hearer The imp tells the deaf. | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Hearer: deaf | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Hearer: quiet | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Talker: tell hearer Quiet? | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Hearer: tell talker From quiet. | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Talker: gossip A gossip the quiet one misses. | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Talker: say Quiet still hears says. | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Hearer: gossip From quiet. | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Hearer: quiet | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Hearer: replay | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Hearer: afk | 1 / 1 |  | same |
| 73 | Talker: tell hearer Tell one while away [[x]] [H. | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Farer: tell hearer Tell two while away. | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Talker: reply A reply while away. | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: tell hearer The imp tells the away. | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Hearer: channels | 1 / 1 |  | same |
| 78 | Hearer: afk | 1 / 1 |  | same |
| 79 | Hearer: replay | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Hearer: replay | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Farer: drop | 2 / 2 |  | same |
| 82 | Talker: tell farer Are you there? | 1 (prompt) / 1 (prompt) |  | same |
| 83 | login Farer | 4 / 4 |  | telnet |
| 84 | Farer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Farer: replay | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 187 / 187 | same |
| 87 | Harnessimp: rngseed 1224 | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Talker: yell Can anyone hear me? | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Talker: yell | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Talker: shout Too low to shout. | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: advance talker 5 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Talker: shout Hello, world! | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Talker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 94 | Farer: shout Too low. | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: shout | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Talker: shout Again! | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Talker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 98 | Harnessimp: shout | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Hearer: quiet | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Talker: shout Quietly missed. | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Talker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 102 | Talker: yell Quietly missed too. | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Hearer: quiet | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Talker: shout | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Talker: channels | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Talker: shout I shout, so I hear shouts again. | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Talker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 108 | Harnessimp: noshout talker | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Talker: shout Muted. | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Talker: yell Muted. | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Talker: channels | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: noshout talker | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 479 / 479 | same |
| 114 | Harnessimp: rngseed 1225 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Talker: gossip A gossip message. | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Hearer: gossip | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Talker: gossip Hearer misses this gossip. | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Hearer: gossip | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Farer: gossip Farer on gossip. | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Talker: auction A auction message. | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Hearer: auction | 1 (prompt) / 1 (prompt) |  | 10 allowed, timing |
| 123 | Talker: auction Hearer misses this auction. | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Hearer: auction | 1 (prompt) / 1 (prompt) |  | 9 allowed, timing |
| 126 | Farer: auction Farer on auction. | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Talker: music A music message. | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Hearer: music | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Talker: music Hearer misses this music. | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Hearer: music | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Farer: music Farer on music. | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Talker: question A question message. | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Hearer: question | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Talker: question Hearer misses this question. | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Hearer: question | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Farer: question Farer on question. | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Talker: answer A answer message. | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Hearer: answer | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Talker: answer Hearer misses this answer. | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Hearer: answer | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Farer: answer Farer on answer. | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Talker: quote A quote message. | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Hearer: quote | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Talker: quote Hearer misses this quote. | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Hearer: quote | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Farer: quote Farer on quote. | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Talker: grats A grats message. | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Hearer: grats | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Talker: grats Hearer misses this grats. | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Hearer: channels | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Hearer: grats | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Farer: grats Farer on grats. | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Talker: .A dot gossip. | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Talker: gossip {R[Gold]{x for sale [Hit me] ]] [[x [/ | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: gossip The imp gossips. | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: nochannels talker | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Talker: gossip Revoked. | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Talker: auction Revoked. | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Talker: music Revoked. | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Talker: question Revoked. | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Talker: answer Revoked. | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Talker: quote Revoked. | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Talker: grats Revoked. | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Talker: channels | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: nochannels talker | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Talker: gossip Restored. | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 290 / 290 | same |
| 172 | Harnessimp: rngseed 1226 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Talker: clan Hello, clan? | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Talker: clan | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: guild talker rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 176 | Harnessimp: guild hearer rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 177 | Talker: clan Hello, clan. | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Hearer: clan | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Talker: clan Hearer misses this. | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Hearer: clan | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Hearer: clan Back on. | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Farer: clan Not in one. | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: immtalk Hello, gods. | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: :A colon immtalk. | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: immtalk | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: channels | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: immtalk | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Talker: immtalk Mortals cannot. | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Talker: :Nor this way. | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 191 / 191 | same |
| 191 | Harnessimp: rngseed 1227 | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Talker: gtell Nobody to tell. | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Hearer: follow talker | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Talker: group hearer | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Talker: gtell Hello, group. | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Hearer: ;A semicolon gtell. | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Talker: gtell | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Hearer: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Talker: gtell A sleeper hears a gtell. | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Hearer: wake | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: notell talker | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Talker: gtell Muted. | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Talker: tell hearer Muted. | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Talker: reply Muted. | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Talker: channels | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: notell talker | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Nearby: gtell Alone. | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Hearer: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 210 | Harnessimp: rngseed 1228 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Talker: pose | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Hearer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Hearer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Hearer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Hearer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Nearby: pose | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Nearby: pose | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Nearby: pose | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Nearby: pose | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Farer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Farer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Farer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Farer: pose | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: pose | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 220 / 220 | same |
| 244 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 1220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1220.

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

### Step 8: `login Talker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Talker: stock WILL ECHO after 'Give me a password for Talker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Talker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker has entered the game.

<<20>>
```

</details>

#### Talker

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Talker (Y/N)? New character.
Give me a password for Talker:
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

### Step 9: `Talker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Hearer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Hearer: stock WILL ECHO after 'Give me a password for Hearer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Hearer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer has entered the game.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer has entered the game.

<<20>>
```

</details>

#### Hearer

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Hearer (Y/N)? New character.
Give me a password for Hearer:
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
Talker the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Hearer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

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

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby has entered the game.

<<20>>
```

</details>

#### Hearer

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
mace flail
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
Hearer the Apprentice of Magic is here.
Talker the Swordpupil is here.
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

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Hearer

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
Nearby the Believer is here.
Hearer the Apprentice of Magic is here.
Talker the Swordpupil is here.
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

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Nearby leaves north.

<<20>>
```

</details>

#### Hearer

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

### Step 17: `Farer: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Hearer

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

### Step 18: `Talker: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 19: `Harnessimp: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
god channel    ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 20: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 75, port 75.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 21: `Harnessimp: rngseed 1221`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1221.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 22: `Talker: say Hello there, everyone.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker says 'Hello there, everyone.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Hello there, everyone.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says 'Hello there, everyone.'

<<20>>
```

</details>

### Step 23: `Talker: say`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Say what?

<<20>>
```

</details>

### Step 24: `Talker: 'Quick hello.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says 'Quick hello.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Quick hello.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says 'Quick hello.'

<<20>>
```

</details>

### Step 25: `Talker: say [Hello] {Rred{x ]] [[x [*`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says '[Hello] {Rred{x ]] [[x [*'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say '[Hello] {Rred{x ]] [[x [*'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says '[Hello] {Rred{x ]] [[x [*'

<<20>>
```

</details>

### Step 26: `Talker: emote waves happily.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker waves happily.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker waves happily.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker waves happily.

<<20>>
```

</details>

### Step 27: `Talker: ,grins.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grins.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker grins.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grins.

<<20>>
```

</details>

### Step 28: `Talker: emote`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Emote what?

<<20>>
```

</details>

### Step 29: `Talker: pmote smiles at Hearer.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker smiles at Hearer.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker smiles at Hearer.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker smiles at you.

<<20>>
```

</details>

### Step 30: `Talker: pmote takes Hearer's hat.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker takes Hearer's hat.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker takes Hearer's hat.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker takes your hat.

<<20>>
```

</details>

### Step 31: `Talker: pmote waves to Hearers, then Hearer's friend, then hearer.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker waves to Hearers, then Hearer's friend, then hearer.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker waves to Hearers, then Hearer's friend, then hearer.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker waves to you, then your friend, then hearer.

<<20>>
```

</details>

### Step 32: `Talker: pmote`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Emote what?

<<20>>
```

</details>

### Step 33: `Harnessimp: say I am here too.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I am here too.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp says 'I am here too.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp says 'I am here too.'

<<20>>
```

</details>

### Step 34: `Hearer: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer goes to sleep.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer goes to sleep.

<<20>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<20>>
```

</details>

### Step 35: `Talker: say Anyone awake?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says 'Anyone awake?'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Anyone awake?'

<<20>>
```

</details>

### Step 36: `Talker: emote taps a foot.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker taps a foot.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker taps a foot.

<<20>>
```

</details>

### Step 37: `Hearer: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer wakes and stands up.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer wakes and stands up.

<<20>>
```

</details>

#### Hearer

Same on both (11 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Talker the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 38: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 83, port 83.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 39: `Harnessimp: rngseed 1222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1222.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 40: `Talker: tell hearer Hi Hearer.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Hearer 'Hi Hearer.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker tells you 'Hi Hearer.'

<<20>>
```

</details>

### Step 41: `Hearer: reply Hi back.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer tells you 'Hi back.'

<<20>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Talker 'Hi back.'

<<20>>
```

</details>

### Step 42: `Talker: tell farer You are far away.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Farer 'You are far away.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker tells you 'You are far away.'

<<20>>
```

</details>

### Step 43: `Farer: reply Yes I am.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer tells you 'Yes I am.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Talker 'Yes I am.'

<<20>>
```

</details>

### Step 44: `Talker: tell hearer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Tell whom what?

<<20>>
```

</details>

### Step 45: `Talker: tell`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Tell whom what?

<<20>>
```

</details>

### Step 46: `Talker: tell nobodyhere hi`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 47: `Nearby: reply hi`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 48: `Hearer: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer goes to sleep.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer goes to sleep.

<<20>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<20>>
```

</details>

### Step 49: `Talker: tell hearer Wake up.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
He can't hear you.

<<20>>
```

</details>

### Step 50: `Harnessimp: tell hearer The imp tells a sleeper.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Hearer 'The imp tells a sleeper.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp tells you 'The imp tells a sleeper.'

<<20>>
```

</details>

### Step 51: `Hearer: reply Zzz.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer tells you 'Zzz.'

<<20>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Harnessimp 'Zzz.'

<<20>>
```

</details>

### Step 52: `Hearer: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer wakes and stands up.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer wakes and stands up.

<<20>>
```

</details>

#### Hearer

Same on both (11 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Talker the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 53: `Hearer: tell talker Over to you.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer tells you 'Over to you.'

<<20>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Talker 'Over to you.'

<<20>>
```

</details>

### Step 54: `Talker: reply Got it.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Hearer 'Got it.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker tells you 'Got it.'

<<20>>
```

</details>

### Step 55: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 351, port 351.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 56: `Harnessimp: rngseed 1223`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1223.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 57: `Hearer: deaf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
From now on, you won't hear tells.

<<20>>
```

</details>

### Step 58: `Talker: tell hearer Are you deaf?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
He is not receiving tells.

<<20>>
```

</details>

### Step 59: `Hearer: tell talker I am deaf.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Your message didn't get through.

<<20>>
```

</details>

### Step 60: `Harnessimp: tell hearer The imp tells the deaf.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Hearer 'The imp tells the deaf.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp tells you 'The imp tells the deaf.'

<<20>>
```

</details>

### Step 61: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          OFF
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 62: `Hearer: deaf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You can now hear tells again.

<<20>>
```

</details>

### Step 63: `Hearer: quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
From now on, you will only hear says and emotes.

<<20>>
```

</details>

### Step 64: `Talker: tell hearer Quiet?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
He is not receiving tells.

<<20>>
```

</details>

### Step 65: `Hearer: tell talker From quiet.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You must turn off quiet mode first.

<<20>>
```

</details>

### Step 66: `Talker: gossip A gossip the quiet one misses.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A gossip the quiet one misses.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'A gossip the quiet one misses.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A gossip the quiet one misses.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A gossip the quiet one misses.'

<<20>>
```

</details>

### Step 67: `Talker: say Quiet still hears says.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says 'Quiet still hears says.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Quiet still hears says.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker says 'Quiet still hears says.'

<<20>>
```

</details>

### Step 68: `Hearer: gossip From quiet.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You must turn off quiet mode first.

<<20>>
```

</details>

### Step 69: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     ON
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 70: `Hearer: quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Quiet mode removed.

<<20>>
```

</details>

### Step 71: `Hearer: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no tells to replay.

<<20>>
```

</details>

### Step 72: `Hearer: afk`

Passes: stock 1, port 1 (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You are now in AFK mode.

<AFK>
```

</details>

### Step 73: `Talker: tell hearer Tell one while away [[x]] [H.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 74: `Farer: tell hearer Tell two while away.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 75: `Talker: reply A reply while away.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 76: `Harnessimp: tell hearer The imp tells the away.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 77: `Hearer: channels`

Passes: stock 1, port 1 (ran 1).

#### Hearer

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
You are AFK.
Your current prompt is: <<%h>>

<AFK>
```

</details>

### Step 78: `Hearer: afk`

Passes: stock 1, port 1 (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
AFK mode removed. Type 'replay' to see tells.

<<20>>
```

</details>

### Step 79: `Hearer: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (6 lines).

<details><summary>output</summary>

```text
Talker tells you 'Tell one while away [[x]] [H.'
Farer tells you 'Tell two while away.'
Talker tells you 'A reply while away.'
Harnessimp tells you 'The imp tells the away.'

<<20>>
```

</details>

### Step 80: `Hearer: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no tells to replay.

<<20>>
```

</details>

### Step 81: `Farer: drop`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 82: `Talker: tell farer Are you there?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer seems to have misplaced his link...try again later.

<<20>>
```

</details>

### Step 83: `login Farer`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Farer: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Reconnecting. Type replay to see missed tells.

<<20>>
```

</details>

### Step 84: `Farer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 85: `Farer: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker tells you 'Are you there?'

<<20>>
```

</details>

### Step 86: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 187, port 187.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 87: `Harnessimp: rngseed 1224`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1224.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 88: `Talker: yell Can anyone hear me?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker yells 'Can anyone hear me?'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You yell 'Can anyone hear me?'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker yells 'Can anyone hear me?'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker yells 'Can anyone hear me?'

<<20>>
```

</details>

### Step 89: `Talker: yell`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Yell what?

<<20>>
```

</details>

### Step 90: `Talker: shout Too low to shout.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 91: `Harnessimp: advance talker 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Talker

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 5.

<<20>>
```

</details>

### Step 92: `Talker: shout Hello, world!`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker shouts 'Hello, world!'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You shout 'Hello, world!'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Hello, world!'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Hello, world!'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Hello, world!'

<<20>>
```

</details>

### Step 93: `Talker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 94: `Farer: shout Too low.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 95: `Harnessimp: shout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer hear shouts.

<<20>>
```

</details>

### Step 96: `Talker: shout Again!`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You shout 'Again!'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Again!'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Again!'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Again!'

<<20>>
```

</details>

### Step 97: `Talker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 98: `Harnessimp: shout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can hear shouts again.

<<20>>
```

</details>

### Step 99: `Hearer: quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
From now on, you will only hear says and emotes.

<<20>>
```

</details>

### Step 100: `Talker: shout Quietly missed.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Quietly missed.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You shout 'Quietly missed.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Quietly missed.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'Quietly missed.'

<<20>>
```

</details>

### Step 101: `Talker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 102: `Talker: yell Quietly missed too.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker yells 'Quietly missed too.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You yell 'Quietly missed too.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker yells 'Quietly missed too.'

<<20>>
```

</details>

### Step 103: `Hearer: quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Quiet mode removed.

<<20>>
```

</details>

### Step 104: `Talker: shout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer hear shouts.

<<20>>
```

</details>

### Step 105: `Talker: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         OFF
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 106: `Talker: shout I shout, so I hear shouts again.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'I shout, so I hear shouts again.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You shout 'I shout, so I hear shouts again.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'I shout, so I hear shouts again.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'I shout, so I hear shouts again.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'I shout, so I hear shouts again.'

<<20>>
```

</details>

### Step 107: `Talker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 108: `Harnessimp: noshout talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOSHOUT set.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't shout!

<<20>>
```

</details>

### Step 109: `Talker: shout Muted.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't shout.

<<20>>
```

</details>

### Step 110: `Talker: yell Muted.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't yell.

<<20>>
```

</details>

### Step 111: `Talker: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>
You cannot shout.

<<20>>
```

</details>

### Step 112: `Harnessimp: noshout talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOSHOUT removed.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

You can shout again.

<<20>>
```

</details>

### Step 113: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 479, port 479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 114: `Harnessimp: rngseed 1225`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1225.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 115: `Talker: gossip A gossip message.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker gossips 'A gossip message.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'A gossip message.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A gossip message.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A gossip message.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A gossip message.'

<<20>>
```

</details>

### Step 116: `Hearer: gossip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Gossip channel is now OFF.

<<20>>
```

</details>

### Step 117: `Talker: gossip Hearer misses this gossip.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Hearer misses this gossip.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'Hearer misses this gossip.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Hearer misses this gossip.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Hearer misses this gossip.'

<<20>>
```

</details>

### Step 118: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         OFF
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 119: `Hearer: gossip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Gossip channel is now ON.

<<20>>
```

</details>

### Step 120: `Farer: gossip Farer on gossip.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer gossips 'Farer on gossip.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer gossips 'Farer on gossip.'

<<20>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer gossips 'Farer on gossip.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer gossips 'Farer on gossip.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'Farer on gossip.'

<<20>>
```

</details>

### Step 121: `Talker: auction A auction message.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker auctions 'A auction message.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You auction 'A auction message.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker auctions 'A auction message.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker auctions 'A auction message.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker auctions 'A auction message.'

<<20>>
```

</details>

### Step 122: `Hearer: auction`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 122.1 (Harnessimp): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

Timing hunk 122.2 (Talker): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

Timing hunk 122.3 (Nearby): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

Timing hunk 122.4 (Farer): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Hearer auctions ''

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 122.5 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
-
-<<20>>␠
```

#### Talker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Hearer auctions ''

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 122.6 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
@@ hunk 122.7 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-<<20>>␠
```

#### Hearer

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Auction channel is now OFF.
You auction ''

&lt;&lt;20&gt;&gt;</pre></td><td><pre>Auction channel is now OFF.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 122.8 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-You auction ''
```

#### Nearby

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Hearer auctions ''

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 122.9 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
-
-<<20>>␠
```

#### Farer

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Hearer auctions ''

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 122.10 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
-
-<<20>>␠
```

### Step 123: `Talker: auction Hearer misses this auction.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker auctions 'Hearer misses this auction.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You auction 'Hearer misses this auction.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker auctions 'Hearer misses this auction.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker auctions 'Hearer misses this auction.'

<<20>>
```

</details>

### Step 124: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        OFF
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 125: `Hearer: auction`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 125.1 (Harnessimp): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

Timing hunk 125.2 (Talker): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

Timing hunk 125.3 (Nearby): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

Timing hunk 125.4 (Farer): stock `output at passes 1`, port `no output`: allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all.

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Hearer auctions ''

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 125.5 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
-
-<<20>>␠
```

#### Talker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Hearer auctions ''

&lt;&lt;24&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 125.6 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
-
-<<24>>␠
```

#### Hearer

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Auction channel is now ON.
You auction ''

&lt;&lt;20&gt;&gt;</pre></td><td><pre>Auction channel is now ON.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 125.7 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-You auction ''
```

#### Nearby

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Hearer auctions ''

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 125.8 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
-
-<<20>>␠
```

#### Farer

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Hearer auctions ''

&lt;&lt;20&gt;&gt;␠</pre></td><td><pre></pre></td></tr></table>

```diff
@@ hunk 125.9 (stock only) allowed: PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all. @@
-Hearer auctions ''
-
-<<20>>␠
```

### Step 126: `Farer: auction Farer on auction.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer auctions 'Farer on auction.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer auctions 'Farer on auction.'

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer auctions 'Farer on auction.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer auctions 'Farer on auction.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You auction 'Farer on auction.'

<<20>>
```

</details>

### Step 127: `Talker: music A music message.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker MUSIC: 'A music message.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You MUSIC: 'A music message.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker MUSIC: 'A music message.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker MUSIC: 'A music message.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker MUSIC: 'A music message.'

<<20>>
```

</details>

### Step 128: `Hearer: music`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Music channel is now OFF.

<<20>>
```

</details>

### Step 129: `Talker: music Hearer misses this music.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker MUSIC: 'Hearer misses this music.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You MUSIC: 'Hearer misses this music.'

<<24>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker MUSIC: 'Hearer misses this music.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker MUSIC: 'Hearer misses this music.'

<<20>>
```

</details>

### Step 130: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          OFF
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 131: `Hearer: music`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Music channel is now ON.

<<20>>
```

</details>

### Step 132: `Farer: music Farer on music.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer MUSIC: 'Farer on music.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer MUSIC: 'Farer on music.'

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer MUSIC: 'Farer on music.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer MUSIC: 'Farer on music.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You MUSIC: 'Farer on music.'

<<20>>
```

</details>

### Step 133: `Talker: question A question message.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker questions 'A question message.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You question 'A question message.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker questions 'A question message.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker questions 'A question message.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker questions 'A question message.'

<<20>>
```

</details>

### Step 134: `Hearer: question`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Q/A channel is now OFF.

<<20>>
```

</details>

### Step 135: `Talker: question Hearer misses this question.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker questions 'Hearer misses this question.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You question 'Hearer misses this question.'

<<24>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker questions 'Hearer misses this question.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker questions 'Hearer misses this question.'

<<20>>
```

</details>

### Step 136: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            OFF
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 137: `Hearer: question`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Q/A channel is now ON.

<<20>>
```

</details>

### Step 138: `Farer: question Farer on question.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer questions 'Farer on question.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer questions 'Farer on question.'

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer questions 'Farer on question.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer questions 'Farer on question.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You question 'Farer on question.'

<<20>>
```

</details>

### Step 139: `Talker: answer A answer message.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker answers 'A answer message.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You answer 'A answer message.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker answers 'A answer message.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker answers 'A answer message.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker answers 'A answer message.'

<<20>>
```

</details>

### Step 140: `Hearer: answer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Q/A channel is now OFF.

<<20>>
```

</details>

### Step 141: `Talker: answer Hearer misses this answer.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker answers 'Hearer misses this answer.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You answer 'Hearer misses this answer.'

<<24>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker answers 'Hearer misses this answer.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker answers 'Hearer misses this answer.'

<<20>>
```

</details>

### Step 142: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            OFF
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 143: `Hearer: answer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Q/A channel is now ON.

<<20>>
```

</details>

### Step 144: `Farer: answer Farer on answer.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer answers 'Farer on answer.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer answers 'Farer on answer.'

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer answers 'Farer on answer.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer answers 'Farer on answer.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You answer 'Farer on answer.'

<<20>>
```

</details>

### Step 145: `Talker: quote A quote message.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker quotes 'A quote message.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You quote 'A quote message.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker quotes 'A quote message.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker quotes 'A quote message.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker quotes 'A quote message.'

<<20>>
```

</details>

### Step 146: `Hearer: quote`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Quote channel is now OFF.

<<20>>
```

</details>

### Step 147: `Talker: quote Hearer misses this quote.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker quotes 'Hearer misses this quote.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You quote 'Hearer misses this quote.'

<<24>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker quotes 'Hearer misses this quote.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker quotes 'Hearer misses this quote.'

<<20>>
```

</details>

### Step 148: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          OFF
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 149: `Hearer: quote`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Quote channel is now ON.

<<20>>
```

</details>

### Step 150: `Farer: quote Farer on quote.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer quotes 'Farer on quote.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer quotes 'Farer on quote.'

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer quotes 'Farer on quote.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer quotes 'Farer on quote.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You quote 'Farer on quote.'

<<20>>
```

</details>

### Step 151: `Talker: grats A grats message.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grats 'A grats message.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You grats 'A grats message.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grats 'A grats message.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grats 'A grats message.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grats 'A grats message.'

<<20>>
```

</details>

### Step 152: `Hearer: grats`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Grats channel is now OFF.

<<20>>
```

</details>

### Step 153: `Talker: grats Hearer misses this grats.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grats 'Hearer misses this grats.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You grats 'Hearer misses this grats.'

<<24>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grats 'Hearer misses this grats.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grats 'Hearer misses this grats.'

<<20>>
```

</details>

### Step 154: `Hearer: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (14 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          OFF
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 155: `Hearer: grats`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Grats channel is now ON.

<<20>>
```

</details>

### Step 156: `Farer: grats Farer on grats.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer grats 'Farer on grats.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer grats 'Farer on grats.'

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Farer grats 'Farer on grats.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer grats 'Farer on grats.'

<<20>>
```

</details>

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You grats 'Farer on grats.'

<<20>>
```

</details>

### Step 157: `Talker: .A dot gossip.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A dot gossip.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'A dot gossip.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A dot gossip.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A dot gossip.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'A dot gossip.'

<<20>>
```

</details>

### Step 158: `Talker: gossip {R[Gold]{x for sale [Hit me] ]] [[x [/`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips '{R[Gold]{x for sale [Hit me] ]] [[x [/'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip '{R[Gold]{x for sale [Hit me] ]] [[x [/'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips '{R[Gold]{x for sale [Hit me] ]] [[x [/'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips '{R[Gold]{x for sale [Hit me] ]] [[x [/'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips '{R[Gold]{x for sale [Hit me] ]] [[x [/'

<<20>>
```

</details>

### Step 159: `Harnessimp: gossip The imp gossips.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'The imp gossips.'

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gossips 'The imp gossips.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gossips 'The imp gossips.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gossips 'The imp gossips.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gossips 'The imp gossips.'

<<20>>
```

</details>

### Step 160: `Harnessimp: nochannels talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOCHANNELS set.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 161: `Talker: gossip Revoked.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 162: `Talker: auction Revoked.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 163: `Talker: music Revoked.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 164: `Talker: question Revoked.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 165: `Talker: answer Revoked.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 166: `Talker: quote Revoked.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 167: `Talker: grats Revoked.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<24>>
```

</details>

### Step 168: `Talker: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>
You cannot use channels.

<<24>>
```

</details>

### Step 169: `Harnessimp: nochannels talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOCHANNELS removed.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The gods have restored your channel priviliges.

<<24>>
```

</details>

### Step 170: `Talker: gossip Restored.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker gossips 'Restored.'

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'Restored.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Restored.'

<<20>>
```

</details>

#### Nearby

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Restored.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Restored.'

<<20>>
```

</details>

### Step 171: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 290, port 290.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 172: `Harnessimp: rngseed 1226`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1226.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 173: `Talker: clan Hello, clan?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't in a clan.

<<24>>
```

</details>

### Step 174: `Talker: clan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't in a clan.

<<24>>
```

</details>

### Step 175: `Harnessimp: guild talker rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 175.1 (Talker): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Talker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;24&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 175.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<24>>␠
```

### Step 176: `Harnessimp: guild hearer rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 176.1 (Hearer): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Hearer

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;20&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 176.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<20>>␠
```

### Step 177: `Talker: clan Hello, clan.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You clan 'Hello, clan.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker clans 'Hello, clan.'

<<20>>
```

</details>

### Step 178: `Hearer: clan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Clan channel is now OFF

<<20>>
```

</details>

### Step 179: `Talker: clan Hearer misses this.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You clan 'Hearer misses this.'

<<24>>
```

</details>

### Step 180: `Hearer: clan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Clan channel is now ON

<<20>>
```

</details>

### Step 181: `Hearer: clan Back on.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer clans 'Back on.'

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You clan 'Back on.'

<<20>>
```

</details>

### Step 182: `Farer: clan Not in one.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't in a clan.

<<20>>
```

</details>

### Step 183: `Harnessimp: immtalk Hello, gods.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp: Hello, gods.

<<20>>
```

</details>

### Step 184: `Harnessimp: :A colon immtalk.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp: A colon immtalk.

<<20>>
```

</details>

### Step 185: `Harnessimp: immtalk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Immortal channel is now OFF

<<20>>
```

</details>

### Step 186: `Harnessimp: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
god channel    OFF
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 187: `Harnessimp: immtalk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Immortal channel is now ON

<<20>>
```

</details>

### Step 188: `Talker: immtalk Mortals cannot.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<24>>
```

</details>

### Step 189: `Talker: :Nor this way.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<24>>
```

</details>

### Step 190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 191, port 191.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 191: `Harnessimp: rngseed 1227`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1227.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 192: `Talker: gtell Nobody to tell.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<24>>
```

</details>

### Step 193: `Hearer: follow talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer now follows you.

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Talker.

<<20>>
```

</details>

### Step 194: `Talker: group hearer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer joins Talker's group.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer joins your group.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Talker's group.

<<20>>
```

</details>

### Step 195: `Talker: gtell Hello, group.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker tells the group 'Hello, group.'

<<20>>
```

</details>

### Step 196: `Hearer: ;A semicolon gtell.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer tells the group 'A semicolon gtell.'

<<24>>
```

</details>

#### Hearer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 197: `Talker: gtell`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Tell your group what?

<<24>>
```

</details>

### Step 198: `Hearer: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer goes to sleep.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer goes to sleep.

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<20>>
```

</details>

### Step 199: `Talker: gtell A sleeper hears a gtell.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker tells the group 'A sleeper hears a gtell.'

<<20>>
```

</details>

### Step 200: `Hearer: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer wakes and stands up.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer wakes and stands up.

<<24>>
```

</details>

#### Hearer

Same on both (11 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Talker the Soldier is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 201: `Harnessimp: notell talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOTELL set.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't tell!

<<24>>
```

</details>

### Step 202: `Talker: gtell Muted.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Your message didn't get through!

<<24>>
```

</details>

### Step 203: `Talker: tell hearer Muted.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Your message didn't get through.

<<24>>
```

</details>

### Step 204: `Talker: reply Muted.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Your message didn't get through.

<<24>>
```

</details>

### Step 205: `Talker: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>
You cannot use tell.

<<24>>
```

</details>

### Step 206: `Harnessimp: notell talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOTELL removed.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

You can tell again.

<<24>>
```

</details>

### Step 207: `Nearby: gtell Alone.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 208: `Hearer: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer stops following you.

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Talker.

<<20>>
```

</details>

### Step 209: `Harnessimp: rngstat`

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

### Step 210: `Harnessimp: rngseed 1228`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1228.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 211: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker grizzles his teeth and looks mean.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You grizzle your teeth and look mean.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grizzles his teeth and looks mean.

<<20>>
```

</details>

### Step 212: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grizzles his teeth and looks mean.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You grizzle your teeth and look mean.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grizzles his teeth and looks mean.

<<20>>
```

</details>

### Step 213: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shows his bulging muscles.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You show your bulging muscles.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shows his bulging muscles.

<<20>>
```

</details>

### Step 214: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

... 98, 99, 100 ... Talker does pushups.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
... 98, 99, 100 ... you do pushups.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

... 98, 99, 100 ... Talker does pushups.

<<20>>
```

</details>

### Step 215: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

... 98, 99, 100 ... Talker does pushups.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
... 98, 99, 100 ... you do pushups.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

... 98, 99, 100 ... Talker does pushups.

<<20>>
```

</details>

### Step 216: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker hits his head, and his eyes roll.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You hit your head, and your eyes roll.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker hits his head, and his eyes roll.

<<20>>
```

</details>

### Step 217: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grizzles his teeth and looks mean.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You grizzle your teeth and look mean.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker grizzles his teeth and looks mean.

<<20>>
```

</details>

### Step 218: `Talker: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shows his bulging muscles.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You show your bulging muscles.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shows his bulging muscles.

<<20>>
```

</details>

### Step 219: `Hearer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer turns into a butterfly, then returns to his normal shape.

<<20>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Hearer turns into a butterfly, then returns to his normal shape.

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You turn into a butterfly, then return to your normal shape.

<<20>>
```

</details>

### Step 220: `Hearer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer sizzles with energy.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer sizzles with energy.

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You sizzle with energy.

<<20>>
```

</details>

### Step 221: `Hearer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer sizzles with energy.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer sizzles with energy.

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You sizzle with energy.

<<20>>
```

</details>

### Step 222: `Hearer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer sizzles with energy.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer sizzles with energy.

<<24>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You sizzle with energy.

<<20>>
```

</details>

### Step 223: `Nearby: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
You nonchalantly turn wine into water.

<<20>>
```

</details>

### Step 224: `Nearby: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel very holy.

<<20>>
```

</details>

### Step 225: `Nearby: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
You nonchalantly turn wine into water.

<<20>>
```

</details>

### Step 226: `Nearby: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Nearby

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel very holy.

<<20>>
```

</details>

### Step 227: `Farer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You wiggle your ears alternately.

<<20>>
```

</details>

### Step 228: `Farer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You wiggle your ears alternately.

<<20>>
```

</details>

### Step 229: `Farer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You perform a small card trick.

<<20>>
```

</details>

### Step 230: `Farer: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
You perform a small card trick.

<<20>>
```

</details>

### Step 231: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Watch your feet, you are juggling granite boulders.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Watch your feet, Harnessimp is juggling granite boulders.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Watch your feet, Harnessimp is juggling granite boulders.

<<20>>
```

</details>

### Step 232: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Everyone is swept off their foot by your hug.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

You are swept off your feet by Harnessimp's hug.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

You are swept off your feet by Harnessimp's hug.

<<20>>
```

</details>

### Step 233: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Four matched Percherons bring in your chariot.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Four matched Percherons bring in Harnessimp's chariot.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Four matched Percherons bring in Harnessimp's chariot.

<<20>>
```

</details>

### Step 234: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Oomph!  You squeeze water out of a granite boulder.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Oomph!  Harnessimp squeezes water out of a granite boulder.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Oomph!  Harnessimp squeezes water out of a granite boulder.

<<20>>
```

</details>

### Step 235: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Atlas asks you to relieve him.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Atlas asks Harnessimp to relieve him.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Atlas asks Harnessimp to relieve him.

<<20>>
```

</details>

### Step 236: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You crack nuts between your fingers.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cracks nuts between his fingers.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cracks nuts between his fingers.

<<20>>
```

</details>

### Step 237: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Four matched Percherons bring in your chariot.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Four matched Percherons bring in Harnessimp's chariot.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Four matched Percherons bring in Harnessimp's chariot.

<<20>>
```

</details>

### Step 238: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A boulder cracks at your frown.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

A boulder cracks at Harnessimp's frown.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

A boulder cracks at Harnessimp's frown.

<<20>>
```

</details>

### Step 239: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You crack nuts between your fingers.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cracks nuts between his fingers.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cracks nuts between his fingers.

<<20>>
```

</details>

### Step 240: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Arnold Schwarzenegger admires your physique.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Arnold Schwarzenegger admires Harnessimp's physique.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Arnold Schwarzenegger admires Harnessimp's physique.

<<20>>
```

</details>

### Step 241: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
... 98, 99, 100 ... you do pushups.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

... 98, 99, 100 ... Harnessimp does pushups.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

... 98, 99, 100 ... Harnessimp does pushups.

<<20>>
```

</details>

### Step 242: `Harnessimp: pose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Four matched Percherons bring in your chariot.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Four matched Percherons bring in Harnessimp's chariot.

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Four matched Percherons bring in Harnessimp's chariot.

<<20>>
```

</details>

### Step 243: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 220, port 220.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 244: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Allowed in this run

- 122.1-122.10 and 125.1-125.9 (`auction` with no argument): PORT-DESIGN under "An empty `auction` only toggles the channel". Stock act_comm.c do_auction toggles (276-285), then falls through to 304-317 and sends "You auction ''" to the player and "<name> auctions ''" to every listener; the port only toggles. The Allows name the step "Hearer: auction".
- 175.1-175.2 and 176.1-176.2 (`guild <name> rom`): PORT-DESIGN under "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds "You are now a member of clan Rom." and never sends it. The Allows name the steps "Harnessimp: guild * rom".

### Fixed before this run (Task 12)

| Hunk then | Step | Stock | Port | Class | Fix |
|---|---|---|---|---|---|
| 1.1, 4.1, 4.2, 8.1, 10.1, 12.1, 14.1 | logins | [Hit Return to continue] | it Return to continue] | DIVERGENCE | The colour pass read "[H" as cursor home (see the help_keywords report). Commit 9074168. |
| 25.1-25.3 | say [Hello] {Rred{x ]] [[x [* | Talker says '[Hello] {Rred{x ]] [[x [*' | Talker says 'ello] {Rred{x ] [x ␇' | DIVERGENCE | "[H" became cursor home, "[*" a bell, and "]]" / "[[" one bracket. Stock act_new copies $T as written (do_say 754-755). Commit 9074168 (stock text) fixed "[H" and "[*"; commit acda42e (terminal.as_typed in act $t/$T, the channel echoes and the kept tells) fixed the doubled brackets. Tests tests/gameplay/test_diff_communication.py. |
| 158.1-158.5 | gossip {R[Gold]{x for sale [Hit me] | ...'{R[Gold]{x for sale [Hit me]' | ...'{Rold]{x for sale it me]' | DIVERGENCE | "[G" and "[H" read as codes. Commit 9074168. This run's gossip also holds "]] [[x [/" and the AFK tell "[[x]] [H"; both match stock. |

With colour codes on (not the default), fix round 1 (commit db7d0fc) keeps the line break, cursor, clear and bell codes out of the active map, so typed text can only colour; tests/gameplay/test_diff_communication.py checks it over the wire. The sweep itself runs with the default (off).
