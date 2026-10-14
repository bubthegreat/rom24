# Differential run: `player_text`

| | |
|---|---|
| Scenario | `player_text` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git dde90d3 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 3 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12, 241 |
| Steps | 300, 528 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 9100 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Seer | 13 / 13 |  | telnet |
| 9 | Seer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Typer | 13 / 13 |  | telnet |
| 11 | Typer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Observa | 13 / 13 |  | telnet |
| 13 | Observa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: advance seer 60 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Seer: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Typer: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Observa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Seer: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Seer: wiznet secure | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Seer: wiznet load | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Seer: wiznet switches | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Seer: wiznet restore | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Seer: wiznet snoops | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Seer: wiznet mobdeaths | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 281 / 281 | same |
| 27 | Harnessimp: rngseed 9101 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Typer: title a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Observa: who | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Observa: whois typer | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Typer: score | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Typer: title x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Observa: who | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Observa: whois typer | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Typer: score | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Typer: title [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Observa: who | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Observa: whois typer | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Typer: score | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17 / 17 | same |
| 44 | Harnessimp: rngseed 9102 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Typer: prompt a ]]b[[ c%c<<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Typer: look | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Typer: prompt x [y] z%c<<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Typer: look | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Typer: prompt [[[ ]]]%c<<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Typer: look | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Typer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: prefix a ]]b[[ c | 3 / 3 |  | 1 allowed |
| 53 | Harnessimp: prefix x [y] z | 3 / 3 |  | 1 allowed |
| 54 | Harnessimp: prefix [[[ ]]] | 3 / 3 |  | 1 allowed |
| 55 | Harnessimp: prefix | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: prefix | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 36 / 36 | same |
| 58 | Harnessimp: rngseed 9103 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Typer: note to all a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Typer: note subject a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Typer: note + a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Typer: note + x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Typer: note + [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Typer: note show | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Typer: note post | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Typer: note to all x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Typer: note subject [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Typer: note + x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Typer: note show | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Typer: note post | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Observa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Observa: note read | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Observa: note read | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: note list | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: note read 1 | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17 / 17 | same |
| 77 | Harnessimp: rngseed 9104 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Typer: description a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Typer: description +x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Typer: description +[[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Observa: look typer | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Typer: description - | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Typer: description | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: look typer | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3 / 3 | same |
| 86 | Harnessimp: rngseed 9105 | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: smote Harnessimp waves a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: smote Harnessimp pokes Typer a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: smote Harnessimp waves x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: smote Harnessimp pokes Typer x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: smote Harnessimp waves [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: smote Harnessimp pokes Typer [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19 / 19 | same |
| 94 | Harnessimp: rngseed 9106 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: log typer | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Typer: say a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Typer: say x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Typer: say [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: log typer | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: snoop typer | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Typer: say a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Typer: say x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Typer: say [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: snoop self | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17 / 17 | same |
| 106 | Harnessimp: rngseed 9107 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: force typer say a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: force typer say x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: force typer say [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Typer: follow harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: flag char typer aff + charm | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: order typer say a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 114 | Harnessimp: order typer say x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 116 | Harnessimp: order typer say [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 118 | Harnessimp: flag char typer aff - charm | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Typer: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 55 / 55 | same |
| 121 | Harnessimp: rngseed 9108 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Typer: alias foo say a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Typer: alias foo say x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Typer: alias bar say [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Typer: alias foo | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Typer: alias | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Typer: foo | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Typer: alias ]]b[[ say | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Typer: alias [y] say | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Typer: alias | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Typer: unalias foo | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Typer: unalias bar | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Typer: unalias ]]b[[ | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Typer: unalias [y] | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 136 | Harnessimp: rngseed 9109 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: echo a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: gecho a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: zecho a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: pecho typer a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: echo x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: gecho x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: zecho x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: pecho typer x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: echo [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: gecho [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: zecho [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: pecho typer [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27 / 27 | same |
| 150 | Harnessimp: rngseed 9110 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: poofin Harnessimp arrives a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: poofin | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: poofout Harnessimp leaves x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: poofout | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: goto 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: poofin Harnessimp [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: poofin | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 160 | Harnessimp: rngseed 9111 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: string mob monster long a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: string mob monster short a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Observa: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: string mob monster desc x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Observa: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: force monster rest | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: force monster stand | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: force monster say hello | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: string mob monster name ]]n[[ monster wiremon | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: stat mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: mwhere monster | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Observa: where monster | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 177 | Harnessimp: rngseed 9112 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: load obj 3022 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: string obj sword name sword wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: string obj wiresword short a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: drop wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: string obj wiresword long x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Observa: look wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: string obj wiresword ed wirekey [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Observa: look wirekey | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: string obj wiresword ed ]]e[[ a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Observa: look ]]e[[ | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: string obj wiresword name sword wiresword ]]k[[ | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Observa: look 2.]]k[[ | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: string obj bag name ]]g[[ wirebag | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: set obj wirebag v1 5 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: put map wirebag | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: drop wirebag | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: stat obj wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: owhere wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Observa: get wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: owhere wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Observa: give wiresword monster | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: owhere wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: stat obj wiresword | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: load obj 3134 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: string obj bench short a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: set obj bench v0 2 | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: set obj bench v2 16 | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Typer: sit bench | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Typer: stand | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 272 / 272 | same |
| 213 | Harnessimp: rngseed 9113 | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Observa: follow monster | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: force monster group observa | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Observa: group | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: stat char observa | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Observa: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 220 | Harnessimp: rngseed 9114 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Seer: wiznet secure | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: clone mob monster | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: restore monster | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Typer: afk | 1 / 1 |  | same |
| 225 | Harnessimp: switch monster | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Seer: mwhere | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: tell typer A tell from the body. | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Typer: afk | 1 / 1 |  | same |
| 230 | Typer: replay | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: switch monster | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Typer: tell monster A tell to the body. | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Typer: afk | 1 / 1 |  | same |
| 234 | Harnessimp: reply A reply from the body. | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Typer: afk | 1 / 1 |  | same |
| 236 | Typer: replay | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Typer: drop | 2 / 2 |  | same |
| 238 | Harnessimp: tell typer A tell while you are gone. | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: reply A reply while you are gone. | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 241 | login Typer | 4 / 4 |  | telnet |
| 242 | Typer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Typer: replay | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: string char typer short x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: switch monster | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: snoop typer | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Seer: wiznet secure | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: snoop self | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: stat char typer | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 182 / 182 | same |
| 252 | Harnessimp: rngseed 9115 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: kill monster | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: wait_out | 8 (prompt) / 8 (prompt) |  | same |
| 256 | Harnessimp: wait_out | 4 (prompt) / 4 (prompt) |  | same |
| 257 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Observa: look | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 124 / 124 | same |
| 261 | Harnessimp: rngseed 9116 | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: load mob 3150 | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: load obj 3022 | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: string obj sword name sword shopsword | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: string obj shopsword short a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: drop shopsword | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: force esme get shopsword | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Observa: list | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: load obj 3200 | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: string obj juke short x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Observa: play list | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: goto 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: string mob kitten short [[[ ]]] | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: goto 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: goto 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 278 | Harnessimp: rngseed 9117 | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: set skill self all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: load obj 3022 | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: string obj sword name sword idsword a ]]b[[ c | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: cast identify idsword | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: wait_out | 25 (prompt) / 25 (prompt) |  | same |
| 284 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: string mob monster short x [y] z | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: give idsword monster | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: cast 'locate object' idsword | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: wait_out | 19 (prompt) / 19 (prompt) |  | same |
| 289 | Harnessimp: cast 'locate object' idsword | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: wait_out | 19 (prompt) / 19 (prompt) |  | same |
| 291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 390 / 390 | same |
| 292 | Harnessimp: rngseed 9118 | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: ban x]]y[[z all | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: ban [a]b newbies | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: ban | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: allow x]]y[[z | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: allow [a]b | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: ban | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 94 / 94 | same |
| 300 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 9100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9100.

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

### Step 8: `login Seer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Seer: stock WILL ECHO after 'Give me a password for Seer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Seer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Seer has entered the game.

<<20>>
```

</details>

#### Seer

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Seer (Y/N)? New character.
Give me a password for Seer:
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

### Step 9: `Seer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Typer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Typer: stock WILL ECHO after 'Give me a password for Typer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Typer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has entered the game.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has entered the game.

<<20>>
```

</details>

#### Typer

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Typer (Y/N)? New character.
Give me a password for Typer:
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
Seer the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Typer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Observa`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Observa: stock WILL ECHO after 'Give me a password for Observa: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Observa: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa has entered the game.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa has entered the game.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa has entered the game.

<<20>>
```

</details>

#### Observa

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Observa (Y/N)? New character.
Give me a password for Observa:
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
Typer the Swordpupil is here.
Seer the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Observa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `Harnessimp: advance seer 60`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 60.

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

### Step 16: `Seer: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 17: `Typer: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 18: `Observa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 19: `Seer: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 20: `Seer: wiznet secure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see secure on wiznet.

<<20>>
```

</details>

### Step 21: `Seer: wiznet load`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see load on wiznet.

<<20>>
```

</details>

### Step 22: `Seer: wiznet switches`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see switches on wiznet.

<<20>>
```

</details>

### Step 23: `Seer: wiznet restore`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see restore on wiznet.

<<20>>
```

</details>

### Step 24: `Seer: wiznet snoops`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see snoops on wiznet.

<<20>>
```

</details>

### Step 25: `Seer: wiznet mobdeaths`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see mobdeaths on wiznet.

<<20>>
```

</details>

### Step 26: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 281, port 281.
RNG trace: 281 draws in 229 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 27: `Harnessimp: rngseed 9101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9101.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 28: `Typer: title a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 29: `Observa: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (8 lines).

<details><summary>output</summary>

```text
[ 1  Human Mag] Observa the Apprentice of Magic
[ 1  Human War] Typer a ]]b[[ c
[60  Human IMP] Seer the Implementor
[60  Human IMP] Harnessimp the Swordpupil

Players found: 4

<<20>>
```

</details>

### Step 30: `Observa: whois typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Typer a ]]b[[ c

<<20>>
```

</details>

### Step 31: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Typer a ]]b[[ c is here.
Seer the Implementor is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 32: `Typer: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Typer a ]]b[[ c, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/167 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are neutral.

<<20>>
```

</details>

### Step 33: `Typer: title x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 34: `Observa: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (8 lines).

<details><summary>output</summary>

```text
[ 1  Human Mag] Observa the Apprentice of Magic
[ 1  Human War] Typer x [y] z
[60  Human IMP] Seer the Implementor
[60  Human IMP] Harnessimp the Swordpupil

Players found: 4

<<20>>
```

</details>

### Step 35: `Observa: whois typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Typer x [y] z

<<20>>
```

</details>

### Step 36: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Typer x [y] z is here.
Seer the Implementor is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 37: `Typer: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Typer x [y] z, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/167 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are neutral.

<<20>>
```

</details>

### Step 38: `Typer: title [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 39: `Observa: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (8 lines).

<details><summary>output</summary>

```text
[ 1  Human Mag] Observa the Apprentice of Magic
[ 1  Human War] Typer [[[ ]]]
[60  Human IMP] Seer the Implementor
[60  Human IMP] Harnessimp the Swordpupil

Players found: 4

<<20>>
```

</details>

### Step 40: `Observa: whois typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Typer [[[ ]]]

<<20>>
```

</details>

### Step 41: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Typer [[[ ]]] is here.
Seer the Implementor is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 42: `Typer: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Typer [[[ ]]], level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/167 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are neutral.

<<20>>
```

</details>

### Step 43: `Harnessimp: rngstat`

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

### Step 44: `Harnessimp: rngseed 9102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9102.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 45: `Typer: prompt a ]]b[[ c%c<<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text
Prompt set to a ]]b[[ c%c<<%h>>

a ]]b[[ c
<<20>>
```

</details>

### Step 46: `Typer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (12 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Observa the Apprentice of Magic is here.
Seer the Implementor is here.
Harnessimp the Swordpupil is here.

a ]]b[[ c
<<20>>
```

</details>

### Step 47: `Typer: prompt x [y] z%c<<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text
Prompt set to x [y] z%c<<%h>>

x [y] z
<<20>>
```

</details>

### Step 48: `Typer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (12 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Observa the Apprentice of Magic is here.
Seer the Implementor is here.
Harnessimp the Swordpupil is here.

x [y] z
<<20>>
```

</details>

### Step 49: `Typer: prompt [[[ ]]]%c<<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text
Prompt set to [[[ ]]]%c<<%h>>

[[[ ]]]
<<20>>
```

</details>

### Step 50: `Typer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (12 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Observa the Apprentice of Magic is here.
Seer the Implementor is here.
Harnessimp the Swordpupil is here.

[[[ ]]]
<<20>>
```

</details>

### Step 51: `Typer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 52: `Harnessimp: prefix a ]]b[[ c`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
&lt;&lt;20&gt;&gt; a ]]b[[ c</pre></td><td><pre>Prefix set to a ]]b[[ c.

&lt;&lt;20&gt;&gt; a ]]b[[ c</pre></td></tr></table>

```diff
@@ hunk 52.1 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`prefix` confirms the new prefix". Stock act_wiz.c do_prefix 4367-4377 builds the 'Prefix set to' or 'Prefix changed to' line and never sends it. @@
+Prefix set to a ]]b[[ c.
```

### Step 53: `Harnessimp: prefix x [y] z`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
&lt;&lt;20&gt;&gt; x [y] z</pre></td><td><pre>Prefix changed to x [y] z.

&lt;&lt;20&gt;&gt; x [y] z</pre></td></tr></table>

```diff
@@ hunk 53.1 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`prefix` confirms the new prefix". Stock act_wiz.c do_prefix 4367-4377 builds the 'Prefix set to' or 'Prefix changed to' line and never sends it. @@
+Prefix changed to x [y] z.
```

### Step 54: `Harnessimp: prefix [[[ ]]]`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
&lt;&lt;20&gt;&gt; [[[ ]]]</pre></td><td><pre>Prefix changed to [[[ ]]].

&lt;&lt;20&gt;&gt; [[[ ]]]</pre></td></tr></table>

```diff
@@ hunk 54.1 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`prefix` confirms the new prefix". Stock act_wiz.c do_prefix 4367-4377 builds the 'Prefix set to' or 'Prefix changed to' line and never sends it. @@
+Prefix changed to [[[ ]]].
```

### Step 55: `Harnessimp: prefix`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prefix removed.

<<20>>
```

</details>

### Step 56: `Harnessimp: prefix`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no prefix to clear.

<<20>>
```

</details>

### Step 57: `Harnessimp: rngstat`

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

### Step 58: `Harnessimp: rngseed 9103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9103.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 59: `Typer: note to all a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 60: `Typer: note subject a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 61: `Typer: note + a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 62: `Typer: note + x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 63: `Typer: note + [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 64: `Typer: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (7 lines).

<details><summary>output</summary>

```text
Typer: a ]]b[[ c
To: all a ]]b[[ c
a ]]b[[ c
x [y] z
[[[ ]]]

<<20>>
```

</details>

### Step 65: `Typer: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 66: `Typer: note to all x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 67: `Typer: note subject [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 68: `Typer: note + x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 69: `Typer: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text
Typer: [[[ ]]]
To: all x [y] z
x [y] z

<<20>>
```

</details>

### Step 70: `Typer: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 71: `Observa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Typer: a ]]b[[ c
[  1N] Typer: [[[ ]]]

<<20>>
```

</details>

### Step 72: `Observa: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (8 lines).

<details><summary>output</summary>

```text
[  0] Typer: a ]]b[[ c
Tue Nov 14 22:13:50 2023
To: all a ]]b[[ c
a ]]b[[ c
x [y] z
[[[ ]]]

<<20>>
```

</details>

### Step 73: `Observa: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Typer: [[[ ]]]
Tue Nov 14 22:13:52 2023
To: all x [y] z
x [y] z

<<20>>
```

</details>

### Step 74: `Harnessimp: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Typer: a ]]b[[ c
[  1N] Typer: [[[ ]]]

<<20>>
```

</details>

### Step 75: `Harnessimp: note read 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Typer: [[[ ]]]
Tue Nov 14 22:13:52 2023
To: all x [y] z
x [y] z

<<20>>
```

</details>

### Step 76: `Harnessimp: rngstat`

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

### Step 77: `Harnessimp: rngseed 9104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9104.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 78: `Typer: description a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text
Your description is:
a ]]b[[ c

<<20>>
```

</details>

### Step 79: `Typer: description +x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text
Your description is:
a ]]b[[ c
x [y] z

<<20>>
```

</details>

### Step 80: `Typer: description +[[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (6 lines).

<details><summary>output</summary>

```text
Your description is:
a ]]b[[ c
x [y] z
[[[ ]]]

<<20>>
```

</details>

### Step 81: `Observa: look typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa looks at Typer.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa looks at Typer.

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Observa looks at you.

<<20>>
```

</details>

#### Observa

Same on both (12 lines).

<details><summary>output</summary>

```text
a ]]b[[ c
x [y] z
[[[ ]]]
Typer is in excellent condition.

Typer is using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<20>>
```

</details>

### Step 82: `Typer: description -`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text
Your description is:
a ]]b[[ c
x [y] z

<<20>>
```

</details>

### Step 83: `Typer: description`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text
Your description is:
a ]]b[[ c
x [y] z

<<20>>
```

</details>

### Step 84: `Harnessimp: look typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
a ]]b[[ c
x [y] z
Typer is in excellent condition.

Typer is using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at Typer.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at you.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp looks at Typer.

<<20>>
```

</details>

### Step 85: `Harnessimp: rngstat`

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

### Step 86: `Harnessimp: rngseed 9105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9105.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 87: `Harnessimp: smote Harnessimp waves a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp waves a ]]b[[ c

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves a ]]b[[ c

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves a ]]b[[ c

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves a ]]b[[ c

<<20>>
```

</details>

### Step 88: `Harnessimp: smote Harnessimp pokes Typer a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp pokes Typer a ]]b[[ c

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes Typer a ]]b[[ c

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes you a ]]b[[ c

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes Typer a ]]b[[ c

<<20>>
```

</details>

### Step 89: `Harnessimp: smote Harnessimp waves x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp waves x [y] z

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves x [y] z

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves x [y] z

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves x [y] z

<<20>>
```

</details>

### Step 90: `Harnessimp: smote Harnessimp pokes Typer x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp pokes Typer x [y] z

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes Typer x [y] z

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes you x [y] z

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes Typer x [y] z

<<20>>
```

</details>

### Step 91: `Harnessimp: smote Harnessimp waves [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp waves [[[ ]]]

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves [[[ ]]]

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves [[[ ]]]

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves [[[ ]]]

<<20>>
```

</details>

### Step 92: `Harnessimp: smote Harnessimp pokes Typer [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp pokes Typer [[[ ]]]

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes Typer [[[ ]]]

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes you [[[ ]]]

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp pokes Typer [[[ ]]]

<<20>>
```

</details>

### Step 93: `Harnessimp: rngstat`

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

### Step 94: `Harnessimp: rngseed 9106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9106.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 95: `Harnessimp: log typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
LOG set.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: log typer

<<20>>
```

</details>

### Step 96: `Typer: say a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typer says 'a ]]b[[ c'

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Typer: say a ]]b[[ c
Typer says 'a ]]b[[ c'

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'a ]]b[[ c'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'a ]]b[[ c'

<<20>>
```

</details>

### Step 97: `Typer: say x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z'

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Typer: say x [y] z
Typer says 'x [y] z'

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'x [y] z'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z'

<<20>>
```

</details>

### Step 98: `Typer: say [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says '[[[ ]]]'

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Typer: say [[[ ]]]
Typer says '[[[ ]]]'

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You say '[[[ ]]]'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says '[[[ ]]]'

<<20>>
```

</details>

### Step 99: `Harnessimp: log typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
LOG removed.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: log typer

<<20>>
```

</details>

### Step 100: `Harnessimp: snoop typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: snoop typer

<<20>>
```

</details>

### Step 101: `Typer: say a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
% say a ]]b[[ c
Typer says 'a ]]b[[ c'
Typer> You say 'a ]]b[[ c'

<<20>>
<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'a ]]b[[ c'

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'a ]]b[[ c'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'a ]]b[[ c'

<<20>>
```

</details>

### Step 102: `Typer: say x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

% say x [y] z
Typer says 'x [y] z'
Typer> You say 'x [y] z'

<<20>>
<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z'

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'x [y] z'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z'

<<20>>
```

</details>

### Step 103: `Typer: say [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

% say [[[ ]]]
Typer says '[[[ ]]]'
Typer> You say '[[[ ]]]'

<<20>>
<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says '[[[ ]]]'

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You say '[[[ ]]]'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says '[[[ ]]]'

<<20>>
```

</details>

### Step 104: `Harnessimp: snoop self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Cancelling all snoops.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: snoop self

<<20>>
```

</details>

### Step 105: `Harnessimp: rngstat`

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

### Step 106: `Harnessimp: rngseed 9107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9107.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 107: `Harnessimp: force typer say a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Typer says 'a ]]b[[ c'
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force typer say a ]]b[[ c
Typer says 'a ]]b[[ c'

<<20>>
```

</details>

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say a ]]b[[ c'.
You say 'a ]]b[[ c'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'a ]]b[[ c'

<<20>>
```

</details>

### Step 108: `Harnessimp: force typer say x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Typer says 'x [y] z'
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force typer say x [y] z
Typer says 'x [y] z'

<<20>>
```

</details>

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say x [y] z'.
You say 'x [y] z'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z'

<<20>>
```

</details>

### Step 109: `Harnessimp: force typer say [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Typer says '[[[ ]]]'
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force typer say [[[ ]]]
Typer says '[[[ ]]]'

<<20>>
```

</details>

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say [[[ ]]]'.
You say '[[[ ]]]'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says '[[[ ]]]'

<<20>>
```

</details>

### Step 110: `Typer: follow harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typer now follows you.

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Harnessimp.

<<20>>
```

</details>

### Step 111: `Harnessimp: flag char typer aff + charm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: flag char typer aff + charm

<<20>>
```

</details>

### Step 112: `Harnessimp: order typer say a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Typer says 'a ]]b[[ c'
Ok.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'a ]]b[[ c'

<<20>>
```

</details>

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp orders you to 'say a ]]b[[ c'.
You say 'a ]]b[[ c'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'a ]]b[[ c'

<<20>>
```

</details>

### Step 113: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 114: `Harnessimp: order typer say x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Typer says 'x [y] z'
Ok.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z'

<<20>>
```

</details>

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp orders you to 'say x [y] z'.
You say 'x [y] z'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z'

<<20>>
```

</details>

### Step 115: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 116: `Harnessimp: order typer say [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Typer says '[[[ ]]]'
Ok.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says '[[[ ]]]'

<<20>>
```

</details>

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp orders you to 'say [[[ ]]]'.
You say '[[[ ]]]'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says '[[[ ]]]'

<<20>>
```

</details>

### Step 117: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 118: `Harnessimp: flag char typer aff - charm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: flag char typer aff - charm

<<20>>
```

</details>

### Step 119: `Typer: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typer stops following you.

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Harnessimp.

<<20>>
```

</details>

### Step 120: `Harnessimp: rngstat`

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

### Step 121: `Harnessimp: rngseed 9108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9108.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 122: `Typer: alias foo say a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
foo is now aliased to 'say a ]]b[[ c'.

<<20>>
```

</details>

### Step 123: `Typer: alias foo say x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
foo is now realiased to 'say x [y] z'.

<<20>>
```

</details>

### Step 124: `Typer: alias bar say [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
bar is now aliased to 'say [[[ ]]]'.

<<20>>
```

</details>

### Step 125: `Typer: alias foo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
foo aliases to 'say x [y] z'.

<<20>>
```

</details>

### Step 126: `Typer: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (5 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    foo:  say x [y] z
    bar:  say [[[ ]]]

<<20>>
```

</details>

### Step 127: `Typer: foo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z '

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z '

<<20>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'x [y] z '

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer says 'x [y] z '

<<20>>
```

</details>

### Step 128: `Typer: alias ]]b[[ say`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
]]b[[ is now aliased to 'say'.

<<20>>
```

</details>

### Step 129: `Typer: alias [y] say`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
[y] is now aliased to 'say'.

<<20>>
```

</details>

### Step 130: `Typer: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (7 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    foo:  say x [y] z
    bar:  say [[[ ]]]
    ]]b[[:  say
    [y]:  say

<<20>>
```

</details>

### Step 131: `Typer: unalias foo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 132: `Typer: unalias bar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 133: `Typer: unalias ]]b[[`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 134: `Typer: unalias [y]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 135: `Harnessimp: rngstat`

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

### Step 136: `Harnessimp: rngseed 9109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9109.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 137: `Harnessimp: echo a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
local> a ]]b[[ c

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: echo a ]]b[[ c
local> a ]]b[[ c

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

a ]]b[[ c

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

a ]]b[[ c

<<20>>
```

</details>

### Step 138: `Harnessimp: gecho a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> a ]]b[[ c

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: gecho a ]]b[[ c
global> a ]]b[[ c

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

a ]]b[[ c

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

a ]]b[[ c

<<20>>
```

</details>

### Step 139: `Harnessimp: zecho a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
zone> a ]]b[[ c

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: zecho a ]]b[[ c
zone> a ]]b[[ c

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

a ]]b[[ c

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

a ]]b[[ c

<<20>>
```

</details>

### Step 140: `Harnessimp: pecho typer a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> a ]]b[[ c

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: pecho typer a ]]b[[ c

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

a ]]b[[ c

<<20>>
```

</details>

### Step 141: `Harnessimp: echo x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
local> x [y] z

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: echo x [y] z
local> x [y] z

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

x [y] z

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

x [y] z

<<20>>
```

</details>

### Step 142: `Harnessimp: gecho x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> x [y] z

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: gecho x [y] z
global> x [y] z

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

x [y] z

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

x [y] z

<<20>>
```

</details>

### Step 143: `Harnessimp: zecho x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
zone> x [y] z

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: zecho x [y] z
zone> x [y] z

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

x [y] z

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

x [y] z

<<20>>
```

</details>

### Step 144: `Harnessimp: pecho typer x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> x [y] z

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: pecho typer x [y] z

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

x [y] z

<<20>>
```

</details>

### Step 145: `Harnessimp: echo [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
local> [[[ ]]]

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: echo [[[ ]]]
local> [[[ ]]]

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

[[[ ]]]

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

[[[ ]]]

<<20>>
```

</details>

### Step 146: `Harnessimp: gecho [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> [[[ ]]]

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: gecho [[[ ]]]
global> [[[ ]]]

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

[[[ ]]]

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

[[[ ]]]

<<20>>
```

</details>

### Step 147: `Harnessimp: zecho [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
zone> [[[ ]]]

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: zecho [[[ ]]]
zone> [[[ ]]]

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

[[[ ]]]

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

[[[ ]]]

<<20>>
```

</details>

### Step 148: `Harnessimp: pecho typer [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> [[[ ]]]

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: pecho typer [[[ ]]]

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

[[[ ]]]

<<20>>
```

</details>

### Step 149: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27, port 27.
RNG trace: 27 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 150: `Harnessimp: rngseed 9110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9110.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 151: `Harnessimp: poofin Harnessimp arrives a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofin is now Harnessimp arrives a ]]b[[ c

<<20>>
```

</details>

### Step 152: `Harnessimp: poofin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofin is Harnessimp arrives a ]]b[[ c

<<20>>
```

</details>

### Step 153: `Harnessimp: poofout Harnessimp leaves x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofout is now Harnessimp leaves x [y] z

<<20>>
```

</details>

### Step 154: `Harnessimp: poofout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofout is Harnessimp leaves x [y] z

<<20>>
```

</details>

### Step 155: `Harnessimp: goto 3001`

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

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves x [y] z

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves x [y] z

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves x [y] z

<<20>>
```

</details>

### Step 156: `Harnessimp: goto 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Observa the Apprentice of Magic is here.
Typer [[[ ]]] is here.
Seer the Implementor is here.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp arrives a ]]b[[ c

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp arrives a ]]b[[ c

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp arrives a ]]b[[ c

<<20>>
```

</details>

### Step 157: `Harnessimp: poofin Harnessimp [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofin is now Harnessimp [[[ ]]]

<<20>>
```

</details>

### Step 158: `Harnessimp: poofin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofin is Harnessimp [[[ ]]]

<<20>>
```

</details>

### Step 159: `Harnessimp: rngstat`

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

### Step 160: `Harnessimp: rngseed 9111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9111.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Harnessimp: load mob 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load mob 3702
Harnessimp has created the monster!

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 162: `Harnessimp: string mob monster long a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string mob monster long a ]]b[[ c

<<31>>
```

</details>

### Step 163: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (12 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
a ]]b[[ c
Harnessimp the Swordpupil is here.
Typer [[[ ]]] is here.
Seer the Implementor is here.

<<20>>
```

</details>

### Step 164: `Harnessimp: string mob monster short a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string mob monster short a ]]b[[ c

<<31>>
```

</details>

### Step 165: `Observa: look monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Observa looks at a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa looks at a ]]b[[ c.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa looks at a ]]b[[ c.

<<20>>
```

</details>

#### Observa

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks mean, but you feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
A ]]b[[ c is in excellent condition.

<<20>>
```

</details>

### Step 166: `Harnessimp: string mob monster desc x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string mob monster desc x [y] z

<<31>>
```

</details>

### Step 167: `Observa: look monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Observa looks at a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa looks at a ]]b[[ c.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa looks at a ]]b[[ c.

<<20>>
```

</details>

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
x [y] zA ]]b[[ c is in excellent condition.

<<20>>
```

</details>

### Step 168: `Harnessimp: force monster rest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A ]]b[[ c sits down and rests.
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force monster rest
A ]]b[[ c sits down and rests.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

A ]]b[[ c sits down and rests.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

A ]]b[[ c sits down and rests.

<<20>>
```

</details>

### Step 169: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (12 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
A ]]b[[ c is resting here.
Harnessimp the Swordpupil is here.
Typer [[[ ]]] is here.
Seer the Implementor is here.

<<20>>
```

</details>

### Step 170: `Harnessimp: force monster stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A ]]b[[ c stands up.
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force monster stand
A ]]b[[ c stands up.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

A ]]b[[ c stands up.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

A ]]b[[ c stands up.

<<20>>
```

</details>

### Step 171: `Harnessimp: force monster say hello`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A ]]b[[ c says 'hello'
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force monster say hello
A ]]b[[ c says 'hello'

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

A ]]b[[ c says 'hello'

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

A ]]b[[ c says 'hello'

<<20>>
```

</details>

### Step 172: `Harnessimp: string mob monster name ]]n[[ monster wiremon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string mob monster name ]]n[[ monster wiremon

<<31>>
```

</details>

### Step 173: `Harnessimp: stat mob monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: ]]n[[ monster wiremon
Vnum: 3702  Format: new  Race: school monster  Group: 0  Sex: none  Room: 3700
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 8/8  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 0  Gold: 0  Silver: 7  Exp: 0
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
Short description: a ]]b[[ c
Long  description: a ]]b[[ c

<<20>>
```

</details>

### Step 174: `Harnessimp: mwhere monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
  1) [ 3702] a ]]b[[ c                    [ 3700] Entrance to Mud School
  2) [ 3705] the wimpy aggressive monster [ 3714] A Cage
  3) [ 3704] the aggressive monster       [ 3713] A Cage
  4) [ 3703] the wimpy monster            [ 3715] A Cage
  5) [ 3702] the monster                  [ 3716] A Cage
  6) [ 7013] the horrifying mudmonster    [ 7412] The stalagmite tunnel
  7) [ 7013] the horrifying mudmonster    [ 7403] Cave T-cross
  8) [ 7000] the horrifying mudmonster    [ 7280] The entrance.
  9) [ 7000] the horrifying mudmonster    [ 7281] The corridor.
 10) [ 7000] the horrifying mudmonster    [ 7281] The corridor.
 11) [ 7013] the horrifying mudmonster    [ 7286] The hells yard
 12) [ 7000] the horrifying mudmonster    [ 7286] The hells yard
 13) [ 7000] the horrifying mudmonster    [ 7103] A muddy bend in the sewer system
 14) [ 7000] the horrifying mudmonster    [ 7103] A muddy bend in the sewer system
 15) [ 9229] the Rock Monster             [ 9242] The Burning Gardens

<<20>>
```

</details>

### Step 175: `Observa: where monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
a ]]b[[ c                    Entrance to Mud School

<<20>>
```

</details>

### Step 176: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.
RNG trace: 96 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 177: `Harnessimp: rngseed 9112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9112.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 178: `Harnessimp: load obj 3022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load obj 3022
Harnessimp has created a long sword!

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

### Step 179: `Harnessimp: string obj sword name sword wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj sword name sword wiresword

<<31>>
```

</details>

### Step 180: `Harnessimp: string obj wiresword short a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj wiresword short a ]]b[[ c

<<31>>
```

</details>

### Step 181: `Harnessimp: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
     a ]]b[[ c
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 182: `Harnessimp: drop wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ]]b[[ c.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ]]b[[ c.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ]]b[[ c.

<<20>>
```

</details>

### Step 183: `Harnessimp: string obj wiresword long x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj wiresword long x [y] z

<<31>>
```

</details>

### Step 184: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     x [y] z
a ]]b[[ c
Harnessimp the Swordpupil is here.
Typer [[[ ]]] is here.
Seer the Implementor is here.

<<20>>
```

</details>

### Step 185: `Observa: look wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
x [y] z

<<20>>
```

</details>

### Step 186: `Harnessimp: string obj wiresword ed wirekey [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj wiresword ed wirekey [[[ ]]]

<<31>>
```

</details>

### Step 187: `Observa: look wirekey`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
[[[ ]]]

<<20>>
```

</details>

### Step 188: `Harnessimp: string obj wiresword ed ]]e[[ a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj wiresword ed ]]e[[ a ]]b[[ c

<<31>>
```

</details>

### Step 189: `Observa: look ]]e[[`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
a ]]b[[ c

<<20>>
```

</details>

### Step 190: `Harnessimp: string obj wiresword name sword wiresword ]]k[[`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj wiresword name sword wiresword ]]k[[

<<31>>
```

</details>

### Step 191: `Observa: look 2.]]k[[`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
You only see one ]]k[[ here.

<<20>>
```

</details>

### Step 192: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load obj 3032
Harnessimp has created a bag!

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 193: `Harnessimp: string obj bag name ]]g[[ wirebag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj bag name ]]g[[ wirebag

<<31>>
```

</details>

### Step 194: `Harnessimp: set obj wirebag v1 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: set obj wirebag v1 5

<<31>>
```

</details>

### Step 195: `Harnessimp: put map wirebag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ]]g[[ is closed.

<<20>>
```

</details>

### Step 196: `Harnessimp: drop wirebag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bag.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

### Step 197: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to Mud School'
Area: 'mud school'
Vnum: 3700  Sector: 0  Light: 4  Healing: 100  Mana: 100
Room flags: 12.
Description:
This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Characters: ]]n[[ harnessimp observa typer seer.
Objects:    ]]g[[ sword.
Door: 0.  To: 3757.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the doorway into the Mud School Building.
Door: 2.  To: 3744.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: You see the one way door into the Arena of Mud School.
Door: 5.  To: 3001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the Temple of Midgaard.

<<20>>
```

</details>

### Step 198: `Harnessimp: stat obj wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name(s): sword wiresword ]]k[[
Vnum: 3022  Format: new  Type: weapon  Resets: 26
Short description: a ]]b[[ c
Long description: x [y] z
Wear bits: take wield
Extra bits: none
Number: 1/1  Weight: 50/50/50 (10th pounds)
Level: 7  Cost: 610  Condition: 0  Timer: 0
In room: 3700  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: 1 2 5 3 0
Weapon type is sword
Damage is 2d5 (average 6)
Damage noun is slash.
Extra description keywords: ']]e[[ wirekey'

<<20>>
```

</details>

### Step 199: `Harnessimp: owhere wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
  1) a ]]b[[ c is in Entrance to Mud School [Room 3700]

<<20>>
```

</details>

### Step 200: `Observa: get wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Observa gets a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa gets a ]]b[[ c.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa gets a ]]b[[ c.

<<20>>
```

</details>

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a ]]b[[ c.

<<20>>
```

</details>

### Step 201: `Harnessimp: owhere wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
  1) a ]]b[[ c is carried by Observa [Room 3700]

<<20>>
```

</details>

### Step 202: `Observa: give wiresword monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Observa gives a ]]b[[ c to a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa gives a ]]b[[ c to a ]]b[[ c.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa gives a ]]b[[ c to a ]]b[[ c.

<<20>>
```

</details>

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a ]]b[[ c to a ]]b[[ c.

<<20>>
```

</details>

### Step 203: `Harnessimp: owhere wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
  1) a ]]b[[ c is carried by a ]]b[[ c [Room 3700]

<<20>>
```

</details>

### Step 204: `Harnessimp: stat obj wiresword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name(s): sword wiresword ]]k[[
Vnum: 3022  Format: new  Type: weapon  Resets: 26
Short description: a ]]b[[ c
Long description: x [y] z
Wear bits: take wield
Extra bits: none
Number: 1/1  Weight: 50/50/50 (10th pounds)
Level: 7  Cost: 610  Condition: 0  Timer: 0
In room: 0  In object: (none)  Carried by: ]]n[[ monster wiremon  Wear_loc: -1
Values: 1 2 5 3 0
Weapon type is sword
Damage is 2d5 (average 6)
Damage noun is slash.
Extra description keywords: ']]e[[ wirekey'

<<20>>
```

</details>

### Step 205: `Harnessimp: load obj 3134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load obj 3134
Harnessimp has created the Bench!

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the Bench!

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the Bench!

<<20>>
```

</details>

### Step 206: `Harnessimp: string obj bench short a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj bench short a ]]b[[ c

<<31>>
```

</details>

### Step 207: `Harnessimp: set obj bench v0 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: set obj bench v0 2

<<31>>
```

</details>

### Step 208: `Harnessimp: set obj bench v2 16`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: set obj bench v2 16

<<31>>
```

</details>

### Step 209: `Typer: sit bench`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typer sits on a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer sits on a ]]b[[ c.

<<31>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You sit on a ]]b[[ c.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer sits on a ]]b[[ c.

<<20>>
```

</details>

### Step 210: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (14 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     A white-painted wooden bench is standing here.
     A small bag.
a ]]b[[ c
Harnessimp the Swordpupil is here.
Typer is sitting on a ]]b[[ c.
Seer the Implementor is here.

<<20>>
```

</details>

### Step 211: `Typer: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer stands up.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer stands up.

<<31>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand up.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer stands up.

<<20>>
```

</details>

### Step 212: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 272, port 272.
RNG trace: 272 draws in 226 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 213: `Harnessimp: rngseed 9113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9113.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 214: `Observa: follow monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow a ]]b[[ c.

<<20>>
```

</details>

### Step 215: `Harnessimp: force monster group observa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Observa joins a ]]b[[ c's group.
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force monster group observa
Observa joins a ]]b[[ c's group.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Observa joins a ]]b[[ c's group.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

You join a ]]b[[ c's group.

<<20>>
```

</details>

### Step 216: `Observa: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (5 lines).

<details><summary>output</summary>

```text
a ]]b[[ c's group:
[ 1 Mob] A ]]b[[ c           8/   8 hp  100/ 100 mana  100/ 100 mv     0 xp
[ 1 Mag] Observa            20/  20 hp  100/ 100 mana  100/ 100 mv  1000 xp

<<20>>
```

</details>

### Step 217: `Harnessimp: stat char observa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Observa
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3700
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: mage  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: ]]n[[ monster wiremon  Leader: ]]n[[ monster wiremon  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 218: `Observa: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following a ]]b[[ c.

<<20>>
```

</details>

### Step 219: `Harnessimp: rngstat`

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

### Step 220: `Harnessimp: rngseed 9114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9114.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `Seer: wiznet secure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see secure on wiznet.

<<31>>
```

</details>

### Step 222: `Harnessimp: clone mob monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ]]b[[ c.
Harnessimp clones a ]]b[[ c.

<<31>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ]]b[[ c.

<<20>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ]]b[[ c.

<<20>>
```

</details>

### Step 223: `Harnessimp: restore monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp restored a ]]b[[ c

<<31>>
```

</details>

### Step 224: `Typer: afk`

Passes: stock 1, port 1 (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You are now in AFK mode.

<AFK>
```

</details>

### Step 225: `Harnessimp: switch monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<8>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp switches into a ]]b[[ c

<<31>>
```

</details>

### Step 226: `Seer: mwhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (6 lines).

<details><summary>output</summary>

```text
  1) Observa is in Entrance to Mud School [3700]
  2) Typer is in Entrance to Mud School [3700]
  3) Seer is in Entrance to Mud School [3700]
  4) Harnessimp (in the body of a ]]b[[ c) is in Entrance to Mud School [3700]

<<31>>
```

</details>

### Step 227: `Harnessimp: tell typer A tell from the body.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<8>>
```

</details>

### Step 228: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp returns from a ]]b[[ c.

<<31>>
```

</details>

### Step 229: `Typer: afk`

Passes: stock 1, port 1 (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
AFK mode removed. Type 'replay' to see tells.

<<20>>
```

</details>

### Step 230: `Typer: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
A ]]b[[ c tells you 'A tell from the body.'

<<20>>
```

</details>

### Step 231: `Harnessimp: switch monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<8>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp switches into a ]]b[[ c

<<31>>
```

</details>

### Step 232: `Typer: tell monster A tell to the body.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typer tells you 'A tell to the body.'

<<8>>
```

</details>

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell a ]]b[[ c 'A tell to the body.'

<<20>>
```

</details>

### Step 233: `Typer: afk`

Passes: stock 1, port 1 (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
You are now in AFK mode.

<AFK>
```

</details>

### Step 234: `Harnessimp: reply A reply from the body.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<8>>
```

</details>

### Step 235: `Typer: afk`

Passes: stock 1, port 1 (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
AFK mode removed. Type 'replay' to see tells.

<<20>>
```

</details>

### Step 236: `Typer: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
A ]]b[[ c tells you 'A reply from the body.'

<<20>>
```

</details>

### Step 237: `Typer: drop`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has lost his link.

<<8>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has lost his link.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has lost his link.

<<20>>
```

</details>

### Step 238: `Harnessimp: tell typer A tell while you are gone.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typer seems to have misplaced his link...try again later.

<<8>>
```

</details>

### Step 239: `Harnessimp: reply A reply while you are gone.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Typer seems to have misplaced his link...try again later.

<<8>>
```

</details>

### Step 240: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp returns from a ]]b[[ c.

<<31>>
```

</details>

### Step 241: `login Typer`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Typer: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has reconnected.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has reconnected.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Typer has reconnected.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Reconnecting. Type replay to see missed tells.

<<20>>
```

</details>

### Step 242: `Typer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 243: `Typer: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text
A ]]b[[ c tells you 'A tell while you are gone.'
A ]]b[[ c tells you 'A reply while you are gone.'

<<20>>
```

</details>

### Step 244: `Harnessimp: string char typer short x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 245: `Harnessimp: switch monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<8>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp switches into a ]]b[[ c

<<31>>
```

</details>

### Step 246: `Harnessimp: snoop typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<8>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

A ]]b[[ c starts snooping on x [y] z

<<31>>
```

</details>

### Step 247: `Seer: wiznet secure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Seer

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see secure on wiznet.

<<31>>
```

</details>

### Step 248: `Harnessimp: snoop self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Cancelling all snoops.

<<8>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log ]]n[[ monster wiremon: snoop self

<<31>>
```

</details>

### Step 249: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 250: `Harnessimp: stat char typer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Typer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3700
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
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
Short description: x [y] z
Long  description: (none)

<<20>>
```

</details>

### Step 251: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 182, port 182.
RNG trace: 182 draws in 156 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 252: `Harnessimp: rngseed 9115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9115.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 253: `Harnessimp: kill monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash scratches a ]]b[[ c.
A ]]b[[ c has quite a few wounds.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp's slash scratches a ]]b[[ c.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp's slash scratches a ]]b[[ c.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp's slash scratches a ]]b[[ c.

<<20>>
```

</details>

### Step 254: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (15 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     A white-painted wooden bench is standing here.
     A small bag.
A ]]b[[ c is here, fighting Harnessimp.
a ]]b[[ c
Harnessimp is here, fighting a ]]b[[ c.
Typer [[[ ]]] is here.
Seer the Implementor is here.

<<20>>
```

</details>

### Step 255: `Harnessimp: wait_out`

Passes: stock 8 (prompt), port 8 (prompt) (ran 8).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

You block a ]]b[[ c's attack with your shield.
Your slash scratches a ]]b[[ c.
A ]]b[[ c is DEAD!!
You receive 0 experience points.
A ]]b[[ c's heart is torn from its chest.

<<20>>
```

</details>

#### Seer

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp's slash scratches a ]]b[[ c.
A ]]b[[ c is DEAD!!
A ]]b[[ c got toasted by Harnessimp at Entrance to Mud School [room 3700]
A ]]b[[ c's heart is torn from its chest.

<<31>>
```

</details>

#### Observa

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp's slash scratches a ]]b[[ c.
A ]]b[[ c is DEAD!!
A ]]b[[ c's heart is torn from its chest.

<<20>>
```

</details>

#### Typer

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp's slash scratches a ]]b[[ c.
A ]]b[[ c is DEAD!!
A ]]b[[ c's heart is torn from its chest.

<<20>>
```

</details>

### Step 256: `Harnessimp: wait_out`

Passes: stock 4 (prompt), port 4 (prompt) (ran 4).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 257: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 258: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Observa: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (16 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     The corpse of a ]]b[[ c is lying here.
     The torn-out heart of a ]]b[[ c is lying here.
     A white-painted wooden bench is standing here.
     A small bag.
a ]]b[[ c
Harnessimp the Swordpupil is here.
Typer [[[ ]]] is here.
Seer the Implementor is here.

<<20>>
```

</details>

### Step 260: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 124, port 124.
RNG trace: 217 draws in 181 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 261: `Harnessimp: rngseed 9116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9116.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 262: `Harnessimp: load mob 3150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load mob 3150
Harnessimp has created Esme!

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Esme!

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Esme!

<<20>>
```

</details>

### Step 263: `Harnessimp: load obj 3022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load obj 3022
Harnessimp has created a long sword!

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

### Step 264: `Harnessimp: string obj sword name sword shopsword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj sword name sword shopsword

<<31>>
```

</details>

### Step 265: `Harnessimp: string obj shopsword short a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj shopsword short a ]]b[[ c

<<31>>
```

</details>

### Step 266: `Harnessimp: drop shopsword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a ]]b[[ c.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ]]b[[ c.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ]]b[[ c.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ]]b[[ c.

<<20>>
```

</details>

### Step 267: `Harnessimp: force esme get shopsword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Esme gets a ]]b[[ c.
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: force esme get shopsword
Esme gets a ]]b[[ c.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Esme gets a ]]b[[ c.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Esme gets a ]]b[[ c.

<<20>>
```

</details>

### Step 268: `Observa: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 7   610  1 ] a ]]b[[ c

<<20>>
```

</details>

### Step 269: `Harnessimp: load obj 3200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load obj 3200
Harnessimp has created the juke!

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the juke!

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the juke!

<<20>>
```

</details>

### Step 270: `Harnessimp: string obj juke short x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj juke short x [y] z

<<31>>
```

</details>

### Step 271: `Observa: play list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Observa

Same on both (11 lines).

<details><summary>output</summary>

```text
X [y] z has the following songs available:
Bullet the Blue Sky                 Camarillo Brillo
Comfortably Numb                    Empire
Imagine                             I Still Haven't Found What I'm...
Jack the Ripper                     The Joker
One Of My Turns                     Red Hill Mining Town
Rock of Ages                        Silent Lucidity
Sweet Child O' Mine                 Welcome to the Jungle
Where the Streets Have No Name      With or Without You

<<20>>
```

</details>

### Step 272: `Harnessimp: goto 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Pet Shop Store
  This is the small dark room in which the Pet Shop Boy keeps his pets.
It is vital that this room be immediately after the pet shop.
A large, trained wolf is here.
A large, loyal rottweiler is here.
A small, quick, loyal beagle is here.
A small loyal puppy is here.
A small loyal kitten is here.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves x [y] z

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves x [y] z

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves x [y] z

<<20>>
```

</details>

### Step 273: `Harnessimp: string mob kitten short [[[ ]]]`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string mob kitten short [[[ ]]]

<<31>>
```

</details>

### Step 274: `Harnessimp: goto 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Pet Shop
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

### Step 275: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Pets for sale:
[ 9]      810 - the wolf
[ 7]      490 - the rottweiler
[ 5]      250 - the beagle
[ 3]       90 - the puppy
[ 1]       10 - [[[ ]]]

<<20>>
```

</details>

### Step 276: `Harnessimp: goto 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     A neon-lit juke box sits in the corner of the bar.
     The corpse of a ]]b[[ c is lying here.
     The torn-out heart of a ]]b[[ c is lying here.
     A white-painted wooden bench is standing here.
     A small bag.
Esme the waitress hums to herself and wonders what you'd like to order.
a ]]b[[ c
Observa the Apprentice of Magic is here.
Typer [[[ ]]] is here.
Seer the Implementor is here.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp [[[ ]]]

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp [[[ ]]]

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp [[[ ]]]

<<20>>
```

</details>

### Step 277: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 98, port 98.
RNG trace: 98 draws in 82 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 278: `Harnessimp: rngseed 9117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9117.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 279: `Harnessimp: set skill self all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: set skill self all 100

<<31>>
```

</details>

### Step 280: `Harnessimp: load obj 3022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load obj 3022
Harnessimp has created a long sword!

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<20>>
```

</details>

### Step 281: `Harnessimp: string obj sword name sword idsword a ]]b[[ c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string obj sword name sword idsword a ]]b[[ c

<<31>>
```

</details>

### Step 282: `Harnessimp: cast identify idsword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Object 'sword idsword a ]]b[[ c' is type weapon, extra flags none.
Weight is 5, value is 610, level is 7.
Weapon type is sword.
Damage is 2d5 (average 6).

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'identify'.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'uoculoihuyl'.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'identify'.

<<20>>
```

</details>

### Step 283: `Harnessimp: wait_out`

Passes: stock 25 (prompt), port 25 (prompt) (ran 25).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 284: `Harnessimp: load mob 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Seer

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Harnessimp: load mob 3702
Harnessimp has created the monster!

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 285: `Harnessimp: string mob monster short x [y] z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: string mob monster short x [y] z

<<31>>
```

</details>

### Step 286: `Harnessimp: give idsword monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a long sword to x [y] z.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a long sword to x [y] z.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a long sword to x [y] z.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a long sword to x [y] z.

<<20>>
```

</details>

### Step 287: `Harnessimp: cast 'locate object' idsword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
One is carried by x [y] z

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'locate object'.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'hiqahz abyzqh'.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'locate object'.

<<20>>
```

</details>

### Step 288: `Harnessimp: wait_out`

Passes: stock 19 (prompt), port 19 (prompt) (ran 19).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 289: `Harnessimp: cast 'locate object' idsword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
One is carried by x [y] z

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'locate object'.

<<31>>
```

</details>

#### Observa

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'hiqahz abyzqh'.

<<20>>
```

</details>

#### Typer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'locate object'.

<<20>>
```

</details>

### Step 290: `Harnessimp: wait_out`

Passes: stock 19 (prompt), port 19 (prompt) (ran 19).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 291: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 390, port 390.
RNG trace: 390 draws in 323 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 292: `Harnessimp: rngseed 9118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9118.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 293: `Harnessimp: ban x]]y[[z all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
x]]y[[z has been banned.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: ban x]]y[[z all

<<31>>
```

</details>

### Step 294: `Harnessimp: ban [a]b newbies`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[a]b has been banned.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: ban [a]b newbies

<<31>>
```

</details>

### Step 295: `Harnessimp: ban`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Banned sites  level  type     status
[a]b            60   newbies  temp
x]]y[[z         60   all      temp

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: ban

<<31>>
```

</details>

### Step 296: `Harnessimp: allow x]]y[[z`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ban on x]]y[[z lifted.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: allow x]]y[[z

<<31>>
```

</details>

### Step 297: `Harnessimp: allow [a]b`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ban on [a]b lifted.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: allow [a]b

<<31>>
```

</details>

### Step 298: `Harnessimp: ban`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No sites banned at this time.

<<20>>
```

</details>

#### Seer

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Harnessimp: ban

<<31>>
```

</details>

### Step 299: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 94, port 94.
RNG trace: 94 draws in 76 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 300: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 297 draws in 241 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
