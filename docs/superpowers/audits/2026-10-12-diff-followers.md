# Differential run: `followers`

| | |
|---|---|
| Scenario | `followers` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 10, 199, 219, 224 |
| Steps | 279, 1327 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Lodestar | 13 / 13 |  | telnet |
| 7 | Lodestar: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Friend | 13 / 13 |  | telnet |
| 9 | Friend: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Third | 13 / 13 |  | telnet |
| 11 | Third: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: rngseed 154000 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Lodestar: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Friend: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Third: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: advance Lodestar 20 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: transfer Lodestar 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: advance Friend 20 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: transfer Friend 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: advance Third 5 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: transfer Third 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 25 | Harnessimp: rngseed 154001 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Lodestar: follow | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Lodestar: follow nobody | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Lodestar: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Lodestar: follow Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Friend: follow Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Friend: follow Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Lodestar: nofollow | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Friend: follow Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Lodestar: nofollow | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Friend: follow Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Third: follow Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Friend: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Friend: follow Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Lodestar: south | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Lodestar: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 41 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Friend: rest | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Lodestar: north | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Lodestar: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 47 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Friend: stand | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Friend: north | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Friend: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 53 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 184 / 184 | same |
| 57 | Harnessimp: rngseed 154002 | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Lodestar: group | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Lodestar: group nobody | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Lodestar: group Friend | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Lodestar: group Friend | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Lodestar: group Friend | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Lodestar: group Third | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Lodestar: group Lodestar | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Lodestar: group Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Lodestar: group | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Friend: group Third | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Friend: group | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Third: group | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 89 / 89 | same |
| 71 | Harnessimp: rngseed 154003 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: set char Lodestar gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: set char Lodestar silver 100 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Lodestar: split | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Lodestar: split 0 | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Lodestar: split 0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Lodestar: split -5 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Lodestar: split 5 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Lodestar: split 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Lodestar: split 0 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Lodestar: split 100 | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Lodestar: split 0 50 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Lodestar: split 31 7 | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Lodestar: split 2 | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Lodestar: split abc | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Lodestar: worth | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Friend: worth | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Third: worth | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Third: split 1 | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Lodestar: group Friend | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Lodestar: group Third | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Lodestar: split 10 | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Lodestar: group Friend | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Lodestar: group Third | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 186 / 186 | same |
| 96 | Harnessimp: rngseed 154004 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: transfer Lodestar 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: transfer Friend 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: transfer Third 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: goto 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: set skill Lodestar haggle 60 | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: set char Lodestar gold 0 | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: set char Lodestar silver 0 | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Lodestar: list | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Lodestar: list wolf | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Lodestar: buy | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Lodestar: buy nothing | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Lodestar: buy wolf | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Lodestar: sell wolf | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Lodestar: value wolf | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: set char Lodestar gold 20 | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Third: buy rottweiler | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: set char Third gold 20 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Third: buy rottweiler | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Lodestar: buy wolf Rover | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Lodestar: buy puppy | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Lodestar: worth | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Lodestar: look | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Lodestar: look rover | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Lodestar: list | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: stat mob rover | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 190 / 190 | same |
| 123 | Harnessimp: rngseed 154005 | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Lodestar: order | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Lodestar: order rover | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Lodestar: order nobody sit | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Lodestar: order self sit | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Lodestar: order Friend sit | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Lodestar: order rover delete | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Lodestar: order rover sit | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 138 | Lodestar: order all stand | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 140 | Lodestar: order rover follow Friend | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 142 | Lodestar: order rover group | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 144 | Lodestar: order all say woof | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 146 | Friend: order rover sit | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Lodestar: group rover | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Lodestar: group | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Lodestar: group Friend | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Lodestar: split 9 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Lodestar: group Friend | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Lodestar: south | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Lodestar: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 155 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Lodestar: look | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Lodestar: recall | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Lodestar: look | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 540 / 540 | same |
| 164 | Harnessimp: rngseed 154006 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: transfer Third 9621 | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: set char Third gold 200 | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: advance Third 30 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Third: list | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Third: buy eagle | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Third: buy tiger | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Third: look | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Third: group | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: transfer Third 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 336 / 336 | same |
| 175 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: rngseed 154007 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: set skill Harnessimp all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: set char Harnessimp mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: restore Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: cast armor rover | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 184 | Harnessimp: cast 'giant strength' rover | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 186 | Harnessimp: cast frenzy rover | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: wait_out | 25 (prompt) / 25 (prompt) |  | same |
| 188 | Harnessimp: cast bless rover | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 190 | Harnessimp: set char rover level 12 | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: set char rover align 350 | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: set char rover silver 3 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: set char rover gold 7 | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: stat mob rover | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Lodestar: save | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Lodestar: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 197 | Lodestar: quit | 1 (closed) / 1 (closed) |  | same |
| 198 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 199 | login Lodestar | 5 / 5 |  | telnet |
| 200 | Lodestar: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Lodestar: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Lodestar: look | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Lodestar: group | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Lodestar: look rover | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: stat mob rover | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Lodestar: order rover sit | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 208 | Lodestar: order rover stand | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 210 | Lodestar: north | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Lodestar: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 212 | Lodestar: south | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Lodestar: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 214 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2561 / 2561 | same |
| 215 | Harnessimp: rngseed 154008 | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Lodestar: order rover south | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Lodestar: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 218 | Lodestar: quit | 1 (closed) / 1 (closed) |  | same |
| 219 | login Lodestar | 5 / 5 |  | telnet |
| 220 | Lodestar: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Lodestar: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Lodestar: look | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Third: quit | 1 (closed) / 1 (closed) |  | same |
| 224 | login Third | 5 / 5 |  | telnet |
| 225 | Third: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Third: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Third: look | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Third: group | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 531 / 531 | same |
| 230 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: rngseed 154009 | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: goto 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: load mob 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: flag mob janitor act + sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: flag mob janitor aff + charm | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: load obj 3129 | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: drop cuffs | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: load obj 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: drop bottle | 1 (prompt) / 1 (prompt) |  | same |
| 243 | step 160 | 160 / 160 |  | same |
| 244 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2622 / 2622 | same |
| 248 | step 160 | 160 / 160 |  | same |
| 249 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5008 / 5008 | same |
| 253 | step 160 | 160 / 160 |  | same |
| 254 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7390 / 7390 | same |
| 258 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: stat mob janitor | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: flag mob janitor aff - charm | 1 (prompt) / 1 (prompt) |  | same |
| 261 | step 80 | 80 / 80 |  | same |
| 262 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8791 / 8791 | same |
| 266 | step 80 | 80 / 80 |  | same |
| 267 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9969 / 9969 | same |
| 271 | step 80 | 80 / 80 |  | same |
| 272 | Lodestar: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Friend: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Third: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11220 / 11220 | same |
| 276 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: stat mob janitor | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 279 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Lodestar`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Lodestar: stock WILL ECHO after 'Give me a password for Lodestar: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Lodestar: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar has entered the game.

<<20>>
```

</details>

#### Lodestar

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Lodestar (Y/N)? New character.
Give me a password for Lodestar:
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

### Step 7: `Lodestar: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Friend`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Friend: stock WILL ECHO after 'Give me a password for Friend: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Friend: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend has entered the game.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend has entered the game.

<<20>>
```

</details>

#### Friend

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Friend (Y/N)? New character.
Give me a password for Friend:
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
Lodestar the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Friend: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Third`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Third: stock WILL ECHO after 'Give me a password for Third: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Third: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Third has entered the game.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Third has entered the game.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Third has entered the game.

<<20>>
```

</details>

#### Third

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Third (Y/N)? New character.
Give me a password for Third:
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
Friend the Swordpupil is here.
Lodestar the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Third: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `Harnessimp: rngseed 154000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154000.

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

### Step 14: `Lodestar: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 15: `Friend: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 16: `Third: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 17: `Harnessimp: advance Lodestar 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 20.

<<20>>
```

</details>

### Step 18: `Harnessimp: transfer Lodestar 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Lodestar disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lodestar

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

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar disappears in a mushroom cloud.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 19: `Harnessimp: advance Friend 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Friend

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 20.

<<20>>
```

</details>

### Step 20: `Harnessimp: transfer Friend 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Friend disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend arrives from a puff of smoke.

<<20>>
```

</details>

#### Friend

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
Lodestar the Knight is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 21: `Harnessimp: advance Third 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 5.

<<20>>
```

</details>

### Step 22: `Harnessimp: transfer Third 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Third disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Third arrives from a puff of smoke.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Third arrives from a puff of smoke.

<<20>>
```

</details>

#### Third

Same on both (16 lines).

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
Friend the Knight is here.
Lodestar the Knight is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 23: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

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
Third the Soldier is here.
Friend the Knight is here.
Lodestar the Knight is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 24: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.
RNG trace: 52605 draws in 14103 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 25: `Harnessimp: rngseed 154001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 26: `Lodestar: follow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Follow whom?

<<20>>
```

</details>

### Step 27: `Lodestar: follow nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 28: `Lodestar: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You already follow yourself.

<<20>>
```

</details>

### Step 29: `Lodestar: follow Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You already follow yourself.

<<20>>
```

</details>

### Step 30: `Friend: follow Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Friend now follows you.

<<20>>
```

</details>

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Lodestar.

<<20>>
```

</details>

### Step 31: `Friend: follow Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text

Friend stops following you.
Friend now follows you.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text
You stop following Lodestar.
You now follow Lodestar.

<<20>>
```

</details>

### Step 32: `Lodestar: nofollow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
You no longer accept followers.
Friend stops following you.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

You stop following Lodestar.

<<20>>
```

</details>

### Step 33: `Friend: follow Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text
Lodestar doesn't seem to want any followers.


<<20>>
```

</details>

### Step 34: `Lodestar: nofollow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You now accept followers.

<<20>>
```

</details>

### Step 35: `Friend: follow Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Friend now follows you.

<<20>>
```

</details>

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Lodestar.

<<20>>
```

</details>

### Step 36: `Third: follow Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Third now follows you.

<<20>>
```

</details>

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Lodestar.

<<20>>
```

</details>

### Step 37: `Friend: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend stops following you.

<<20>>
```

</details>

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Lodestar.

<<20>>
```

</details>

### Step 38: `Friend: follow Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend now follows you.

<<20>>
```

</details>

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Lodestar.

<<20>>
```

</details>

### Step 39: `Lodestar: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Lodestar leaves south.
Third leaves south.
Friend leaves south.

<<20>>
```

</details>

#### Lodestar

Same on both (10 lines).

<details><summary>output</summary>

```text
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
Third has arrived.
Friend has arrived.

<<20>>
```

</details>

#### Friend

Same on both (14 lines).

<details><summary>output</summary>

```text

Lodestar leaves south.
Third leaves south.
You follow Lodestar.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
Third the Soldier is here.
Lodestar the Knight is here.

<<20>>
```

</details>

#### Third

Same on both (13 lines).

<details><summary>output</summary>

```text

Lodestar leaves south.
You follow Lodestar.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
Lodestar the Knight is here.
Friend has arrived.

<<20>>
```

</details>

### Step 40: `Lodestar: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 41: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 42: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 43: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 44: `Friend: rest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend sits down and rests.

<<20>>
```

</details>

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
You rest.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend sits down and rests.

<<20>>
```

</details>

### Step 45: `Lodestar: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has arrived.
Third has arrived.

<<20>>
```

</details>

#### Lodestar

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
Third has arrived.

<<20>>
```

</details>

#### Friend

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar leaves north.
Third leaves north.

<<20>>
```

</details>

#### Third

Same on both (17 lines).

<details><summary>output</summary>

```text

Lodestar leaves north.
You follow Lodestar.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Lodestar the Knight is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 46: `Lodestar: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 47: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 48: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 50: `Friend: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand up.

<<20>>
```

</details>

### Step 51: `Friend: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend has arrived.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend has arrived.

<<20>>
```

</details>

#### Friend

Same on both (15 lines).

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
Third the Soldier is here.
Lodestar the Knight is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend has arrived.

<<20>>
```

</details>

### Step 52: `Friend: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 53: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 54: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 55: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 56: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 184, port 184.
RNG trace: 184 draws in 148 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 57: `Harnessimp: rngseed 154002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 58: `Lodestar: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
Lodestar's group:
[20 War] Lodestar           20/ 240 hp  100/ 138 mana   98/ 214 mv 20000 xp

<<20>>
```

</details>

### Step 59: `Lodestar: group nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 60: `Lodestar: group Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Friend joins your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Lodestar's group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<20>>
```

</details>

### Step 61: `Lodestar: group Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Friend from his group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You remove Friend from your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes you from his group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Friend from his group.

<<20>>
```

</details>

### Step 62: `Lodestar: group Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Friend joins your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Lodestar's group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<20>>
```

</details>

### Step 63: `Lodestar: group Third`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Third joins Lodestar's group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Third joins your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Third joins Lodestar's group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Lodestar's group.

<<20>>
```

</details>

### Step 64: `Lodestar: group Lodestar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar joins Lodestar's group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Lodestar joins your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar joins Lodestar's group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar joins Lodestar's group.

<<20>>
```

</details>

### Step 65: `Lodestar: group Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp isn't following you.

<<20>>
```

</details>

### Step 66: `Lodestar: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (6 lines).

<details><summary>output</summary>

```text
Lodestar's group:
[ 5 War] Third              20/  66 hp  100/ 108 mana   98/ 124 mv  5000 xp
[20 War] Friend             20/ 239 hp  100/ 138 mana   98/ 214 mv 20000 xp
[20 War] Lodestar           20/ 240 hp  100/ 138 mana   98/ 214 mv 20000 xp

<<20>>
```

</details>

### Step 67: `Friend: group Third`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
But you are following someone else!

<<20>>
```

</details>

### Step 68: `Friend: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (6 lines).

<details><summary>output</summary>

```text
Lodestar's group:
[ 5 War] Third              20/  66 hp  100/ 108 mana   98/ 124 mv  5000 xp
[20 War] Friend             20/ 239 hp  100/ 138 mana   98/ 214 mv 20000 xp
[20 War] Lodestar           20/ 240 hp  100/ 138 mana   98/ 214 mv 20000 xp

<<20>>
```

</details>

### Step 69: `Third: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (6 lines).

<details><summary>output</summary>

```text
Lodestar's group:
[ 5 War] Third              20/  66 hp  100/ 108 mana   98/ 124 mv  5000 xp
[20 War] Friend             20/ 239 hp  100/ 138 mana   98/ 214 mv 20000 xp
[20 War] Lodestar           20/ 240 hp  100/ 138 mana   98/ 214 mv 20000 xp

<<20>>
```

</details>

### Step 70: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 89, port 89.
RNG trace: 89 draws in 77 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 71: `Harnessimp: rngseed 154003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 72: `Harnessimp: set char Lodestar gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 73: `Harnessimp: set char Lodestar silver 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 74: `Lodestar: split`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Split how much?

<<20>>
```

</details>

### Step 75: `Lodestar: split 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You hand out zero coins, but no one notices.

<<20>>
```

</details>

### Step 76: `Lodestar: split 0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You hand out zero coins, but no one notices.

<<20>>
```

</details>

### Step 77: `Lodestar: split -5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Your group wouldn't like that.

<<20>>
```

</details>

### Step 78: `Lodestar: split 5 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Your group wouldn't like that.

<<20>>
```

</details>

### Step 79: `Lodestar: split 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't have that much to split.

<<20>>
```

</details>

### Step 80: `Lodestar: split 0 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't have that much to split.

<<20>>
```

</details>

### Step 81: `Lodestar: split 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You split 100 silver coins. Your share is 34 silver.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar splits 100 silver coins. Your share is 33 silver.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar splits 100 silver coins. Your share is 33 silver.

<<20>>
```

</details>

### Step 82: `Lodestar: split 0 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You split 50 gold coins. Your share is 18 gold.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar splits 50 gold coins. Your share is 16 gold.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar splits 50 gold coins. Your share is 16 gold.

<<20>>
```

</details>

### Step 83: `Lodestar: split 31 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
You split 31 silver coins. Your share is 11 silver.
You split 7 gold coins. Your share is 3 gold.

<<20>>
```

</details>

#### Friend

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar splits 31 silver and 7 gold coins, giving you 10 silver and 2 gold.


<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar splits 31 silver and 7 gold coins, giving you 10 silver and 2 gold.


<<20>>
```

</details>

### Step 84: `Lodestar: split 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Don't even bother, cheapskate.

<<20>>
```

</details>

### Step 85: `Lodestar: split abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You hand out zero coins, but no one notices.

<<20>>
```

</details>

### Step 86: `Lodestar: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 64 gold, 14 silver, and 20000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 87: `Friend: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 18 gold, 43 silver, and 20000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 88: `Third: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 18 gold, 43 silver, and 5000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 89: `Third: split 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
Don't even bother, cheapskate.

<<20>>
```

</details>

### Step 90: `Lodestar: group Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Friend from his group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You remove Friend from your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes you from his group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Friend from his group.

<<20>>
```

</details>

### Step 91: `Lodestar: group Third`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Third from his group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You remove Third from your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Third from his group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes you from his group.

<<20>>
```

</details>

### Step 92: `Lodestar: split 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Just keep it all.

<<20>>
```

</details>

### Step 93: `Lodestar: group Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Friend joins your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Lodestar's group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<20>>
```

</details>

### Step 94: `Lodestar: group Third`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Third joins Lodestar's group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Third joins your group.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Third joins Lodestar's group.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Lodestar's group.

<<20>>
```

</details>

### Step 95: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 186, port 186.
RNG trace: 186 draws in 156 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 96: `Harnessimp: rngseed 154004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 97: `Harnessimp: transfer Lodestar 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Lodestar disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lodestar

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Pet Shop
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar disappears in a mushroom cloud.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 98: `Harnessimp: transfer Friend 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Friend disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend arrives from a puff of smoke.

<<20>>
```

</details>

#### Friend

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Pet Shop
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
Lodestar the Knight is here.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 99: `Harnessimp: transfer Third 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Third disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Third arrives from a puff of smoke.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Third arrives from a puff of smoke.

<<20>>
```

</details>

#### Third

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Pet Shop
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
Friend the Knight is here.
Lodestar the Knight is here.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

### Step 100: `Harnessimp: goto 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Pet Shop
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
Third the Soldier is here.
Friend the Knight is here.
Lodestar the Knight is here.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 101: `Harnessimp: set skill Lodestar haggle 60`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 102: `Harnessimp: set char Lodestar gold 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 103: `Harnessimp: set char Lodestar silver 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 104: `Lodestar: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (8 lines).

<details><summary>output</summary>

```text
Pets for sale:
[ 9]      810 - the wolf
[ 7]      490 - the rottweiler
[ 5]      250 - the beagle
[ 3]       90 - the puppy
[ 1]       10 - the kitten

<<20>>
```

</details>

### Step 105: `Lodestar: list wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (8 lines).

<details><summary>output</summary>

```text
Pets for sale:
[ 9]      810 - the wolf
[ 7]      490 - the rottweiler
[ 5]      250 - the beagle
[ 3]       90 - the puppy
[ 1]       10 - the kitten

<<20>>
```

</details>

### Step 106: `Lodestar: buy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Buy what?

<<20>>
```

</details>

### Step 107: `Lodestar: buy nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Sorry, you can't buy that here.

<<20>>
```

</details>

### Step 108: `Lodestar: buy wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't afford it.

<<20>>
```

</details>

### Step 109: `Lodestar: sell wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
The pet shop boy tells you 'You don't have that item'.

<<20>>
```

</details>

### Step 110: `Lodestar: value wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
The pet shop boy tells you 'You don't have that item'.

<<20>>
```

</details>

### Step 111: `Harnessimp: set char Lodestar gold 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 112: `Third: buy rottweiler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
You're not powerful enough to master this pet.

<<20>>
```

</details>

### Step 113: `Harnessimp: set char Third gold 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 114: `Third: buy rottweiler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
You're not powerful enough to master this pet.

<<20>>
```

</details>

### Step 115: `Lodestar: buy wolf Rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar bought the wolf as a pet.

<<20>>
```

</details>

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text
You haggle the price down to 734 coins.
The wolf now follows you.
Enjoy your pet.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar bought the wolf as a pet.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar bought the wolf as a pet.

<<20>>
```

</details>

### Step 116: `Lodestar: buy puppy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You already own a pet.

<<20>>
```

</details>

### Step 117: `Lodestar: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 12 gold, 66 silver, and 20000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 118: `Lodestar: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (10 lines).

<details><summary>output</summary>

```text
The Pet Shop
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
(Charmed) A large, trained wolf is here.
Harnessimp the Swordpupil is here.
Third the Soldier is here.
Friend the Knight is here.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

### Step 119: `Lodestar: look rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar looks at the wolf.

<<20>>
```

</details>

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text
The wolf looks like a strong, fearless fighter.
A neck tag says 'I belong to Lodestar'.
The wolf is in excellent condition.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar looks at the wolf.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar looks at the wolf.

<<20>>
```

</details>

### Step 120: `Lodestar: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (8 lines).

<details><summary>output</summary>

```text
Pets for sale:
[ 9]      810 - the wolf
[ 7]      490 - the rottweiler
[ 5]      250 - the beagle
[ 3]       90 - the puppy
[ 1]       10 - the kitten

<<20>>
```

</details>

### Step 121: `Harnessimp: stat mob rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: wolf pet rover
Vnum: 3094  Format: new  Race: wolf  Group: 0  Sex: female  Room: 3031
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 103/103  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 70
Hit: 3  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by detect_hidden charm dark_vision
Master: Lodestar  Leader: Lodestar  Pet: (none)
Short description: the wolf
Long  description: A large, trained wolf is here.

<<20>>
```

</details>

### Step 122: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 190, port 190.
RNG trace: 190 draws in 156 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 123: `Harnessimp: rngseed 154005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 124: `Lodestar: order`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Order whom to do what?

<<20>>
```

</details>

### Step 125: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 126: `Lodestar: order rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Order whom to do what?

<<20>>
```

</details>

### Step 127: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 128: `Lodestar: order nobody sit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 129: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 130: `Lodestar: order self sit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Aye aye, right away!

<<20>>
```

</details>

### Step 131: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 132: `Lodestar: order Friend sit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Do it yourself!

<<20>>
```

</details>

### Step 133: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 134: `Lodestar: order rover delete`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
That will NOT be done.

<<20>>
```

</details>

### Step 135: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 136: `Lodestar: order rover sit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf sits down on the ground.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf sits down on the ground.
Ok.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf sits down on the ground.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf sits down on the ground.

<<20>>
```

</details>

### Step 137: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 138: `Lodestar: order all stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf stands up.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf stands up.
Ok.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf stands up.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf stands up.

<<20>>
```

</details>

### Step 139: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 140: `Lodestar: order rover follow Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 141: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 142: `Lodestar: order rover group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 143: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 144: `Lodestar: order all say woof`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf says 'woof'

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf says 'woof'
Ok.

<<26>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf says 'woof'

<<26>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf says 'woof'

<<24>>
```

</details>

### Step 145: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 146: `Friend: order rover sit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (3 lines).

<details><summary>output</summary>

```text
Do it yourself!

<<26>>
```

</details>

### Step 147: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 148: `Lodestar: group rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't remove charmed mobs from your group.

<<26>>
```

</details>

### Step 149: `Lodestar: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (7 lines).

<details><summary>output</summary>

```text
Lodestar's group:
[ 9 Mob] The wolf          103/ 103 hp  100/ 100 mana  100/ 100 mv     0 xp
[ 5 War] Third              24/  66 hp  101/ 108 mana  113/ 124 mv  5000 xp
[20 War] Friend             26/ 239 hp  102/ 138 mana  118/ 214 mv 20000 xp
[20 War] Lodestar           26/ 240 hp  102/ 138 mana  118/ 214 mv 20000 xp

<<26>>
```

</details>

### Step 150: `Lodestar: group Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Friend from his group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You remove Friend from your group.

<<26>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes you from his group.

<<26>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar removes Friend from his group.

<<24>>
```

</details>

### Step 151: `Lodestar: split 9`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
You split 9 silver coins. Your share is 5 silver.

<<26>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar splits 9 silver coins. Your share is 4 silver.

<<24>>
```

</details>

### Step 152: `Lodestar: group Friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<20>>
```

</details>

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Friend joins your group.

<<26>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Lodestar's group.

<<26>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Friend joins Lodestar's group.

<<24>>
```

</details>

### Step 153: `Lodestar: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Lodestar leaves south.
The wolf leaves south.
Third leaves south.
Friend leaves south.

<<20>>
```

</details>

#### Lodestar

Same on both (8 lines).

<details><summary>output</summary>

```text
Alley at Levee
  You are standing in the alley which continues east and west.  South of
here you see the levee.  North is the Pet Shop.
The wolf has arrived.
Third has arrived.
Friend has arrived.

<<26>>
```

</details>

#### Friend

Same on both (13 lines).

<details><summary>output</summary>

```text

Lodestar leaves south.
The wolf leaves south.
Third leaves south.
You follow Lodestar.
Alley at Levee
  You are standing in the alley which continues east and west.  South of
here you see the levee.  North is the Pet Shop.
Third the Soldier is here.
(Charmed) A large, trained wolf is here.
Lodestar the Knight is here.

<<26>>
```

</details>

#### Third

Same on both (12 lines).

<details><summary>output</summary>

```text

Lodestar leaves south.
The wolf leaves south.
You follow Lodestar.
Alley at Levee
  You are standing in the alley which continues east and west.  South of
here you see the levee.  North is the Pet Shop.
(Charmed) A large, trained wolf is here.
Lodestar the Knight is here.
Friend has arrived.

<<24>>
```

</details>

### Step 154: `Lodestar: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 155: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 156: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 157: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<24>>
```

</details>

### Step 158: `Lodestar: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (8 lines).

<details><summary>output</summary>

```text
Alley at Levee
  You are standing in the alley which continues east and west.  South of
here you see the levee.  North is the Pet Shop.
Friend the Knight is here.
Third the Soldier is here.
(Charmed) A large, trained wolf is here.

<<26>>
```

</details>

### Step 159: `Lodestar: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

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
Hassan is here, waiting to dispense some justice.
The wolf appears in the room.

<<26>>
```

</details>

#### Friend

Same on both (7 lines).

<details><summary>output</summary>

```text

Lodestar prays for transportation!
Lodestar disappears.
The wolf prays for transportation!
The wolf disappears.

<<26>>
```

</details>

#### Third

Same on both (7 lines).

<details><summary>output</summary>

```text

Lodestar prays for transportation!
Lodestar disappears.
The wolf prays for transportation!
The wolf disappears.

<<24>>
```

</details>

### Step 160: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 161: `Lodestar: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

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
(Charmed) A large, trained wolf is here.
Hassan is here, waiting to dispense some justice.

<<26>>
```

</details>

### Step 162: `Harnessimp: goto 3001`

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
(Charmed) A large, trained wolf is here.
Lodestar the Knight is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<26>>
```

</details>

### Step 163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 540, port 540.
RNG trace: 540 draws in 456 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 164: `Harnessimp: rngseed 154006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 165: `Harnessimp: transfer Third 9621`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

Third disappears in a mushroom cloud.

<<26>>
```

</details>

#### Third

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Nabil's Exotic Animals
  You stand in a large building decorated with black marble and red satin.
A lavishly flourished sign details several exotics creatures and Nabil's
smiling face.  Cages crowd the room, some large, some small, and filled with
animals from the four corners of the world.  Various feeding and grooming
supplies fill the back half of the room, along with an assortment of
leashes for everything from giant rats to minotaur lizards.
Nabil, purveyor of exotic pets, is waiting to serve you.

<<24>>
```

</details>

### Step 166: `Harnessimp: set char Third gold 200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 167: `Harnessimp: advance Third 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<24>>
```

</details>

### Step 168: `Third: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (6 lines).

<details><summary>output</summary>

```text
Pets for sale:
[12]     1440 - the eagle
[15]     2250 - the lion
[20]     4000 - the tiger

<<24>>
```

</details>

### Step 169: `Third: buy eagle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text
The eagle now follows you.
Enjoy your pet.

<<24>>
```

</details>

### Step 170: `Third: buy tiger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
You already own a pet.

<<24>>
```

</details>

### Step 171: `Third: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (11 lines).

<details><summary>output</summary>

```text
Nabil's Exotic Animals
  You stand in a large building decorated with black marble and red satin.
A lavishly flourished sign details several exotics creatures and Nabil's
smiling face.  Cages crowd the room, some large, some small, and filled with
animals from the four corners of the world.  Various feeding and grooming
supplies fill the back half of the room, along with an assortment of
leashes for everything from giant rats to minotaur lizards.
(Charmed) A loyal eagle circles overhead.
Nabil, purveyor of exotic pets, is waiting to serve you.

<<24>>
```

</details>

### Step 172: `Third: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (7 lines).

<details><summary>output</summary>

```text
Lodestar's group:
[ 9 Mob] The wolf          103/ 103 hp  100/ 100 mana   50/ 100 mv     0 xp
[30 War] Third              24/ 332 hp  101/ 158 mana  112/ 274 mv 30000 xp
[20 War] Friend             26/ 239 hp  102/ 138 mana  117/ 214 mv 20000 xp
[20 War] Lodestar           26/ 240 hp  102/ 138 mana   58/ 214 mv 20000 xp

<<24>>
```

</details>

### Step 173: `Harnessimp: transfer Third 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Third arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Third arrives from a puff of smoke.

<<26>>
```

</details>

#### Third

Same on both (17 lines).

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
(Charmed) A large, trained wolf is here.
Lodestar the Knight is here.
Hassan is here, waiting to dispense some justice.

<<24>>
```

</details>

### Step 174: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 336, port 336.
RNG trace: 336 draws in 292 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 175: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 176: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 177: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<24>>
```

</details>

### Step 178: `Harnessimp: rngseed 154007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 179: `Harnessimp: set skill Harnessimp all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 180: `Harnessimp: set char Harnessimp mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 181: `Harnessimp: restore Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 182: `Harnessimp: cast armor rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wolf is protected by your magic.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'armor'.

<<26>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'armor'.

<<24>>
```

</details>

### Step 183: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 184: `Harnessimp: cast 'giant strength' rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wolf's muscles surge with heightened power.

<<20>>
```

</details>

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'giant strength'.
The wolf's muscles surge with heightened power.

<<26>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'giant strength'.
The wolf's muscles surge with heightened power.

<<24>>
```

</details>

### Step 185: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 186: `Harnessimp: cast frenzy rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wolf gets a wild look in her eyes!

<<20>>
```

</details>

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'frenzy'.
The wolf gets a wild look in her eyes!

<<26>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'frenzy'.
The wolf gets a wild look in her eyes!

<<24>>
```

</details>

### Step 187: `Harnessimp: wait_out`

Passes: stock 25 (prompt), port 25 (prompt) (ran 25).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 188: `Harnessimp: cast bless rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You grant the wolf the favor of your god.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'bless'.

<<26>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'bless'.

<<24>>
```

</details>

### Step 189: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 190: `Harnessimp: set char rover level 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 191: `Harnessimp: set char rover align 350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 192: `Harnessimp: set char rover silver 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 193: `Harnessimp: set char rover gold 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 194: `Harnessimp: stat mob rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (30 lines).

<details><summary>output</summary>

```text
Name: wolf pet rover
Vnum: 3094  Format: new  Race: wolf  Group: 0  Sex: female  Room: 3001
Count: 2  Killed: 0
Str: 13(17)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 103/103  Mana: 100/100  Move: 50/100  Practices: 0
Lv: 12  Class: mobile  Align: 350  Gold: 7  Silver: 3  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 17  Dam: 11  Saves: -5  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by detect_hidden charm dark_vision
Master: Lodestar  Leader: Lodestar  Pet: (none)
Short description: the wolf
Long  description: A large, trained wolf is here.
Spell: 'bless' modifies save vs spell by -5 for 51 hours with bits none, level 45.
Spell: 'bless' modifies hit roll by 5 for 51 hours with bits none, level 45.
Spell: 'frenzy' modifies armor class by 30 for 15 hours with bits none, level 45.
Spell: 'frenzy' modifies damage roll by 7 for 15 hours with bits none, level 45.
Spell: 'frenzy' modifies hit roll by 7 for 15 hours with bits none, level 45.
Spell: 'giant strength' modifies strength by 4 for 45 hours with bits none, level 45.
Spell: 'armor' modifies armor class by -20 for 24 hours with bits none, level 45.

<<20>>
```

</details>

### Step 195: `Lodestar: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<26>>
```

</details>

### Step 196: `Lodestar: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 197: `Lodestar: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has left the game.
The wolf slowly fades away.

<<20>>
```

</details>

#### Lodestar

Same on both (6 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
The wolf stops following you.
Third stops following you.
Friend stops following you.
[connection closed]

```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

You stop following Lodestar.

<<26>>
```

</details>

#### Third

Same on both (6 lines).

<details><summary>output</summary>

```text

Lodestar has left the game.
The wolf slowly fades away.
You stop following Lodestar.

<<24>>
```

</details>

### Step 198: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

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
Third the Overlord is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 199: `login Lodestar`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Lodestar: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has entered the game.
The wolf has entered the game.

<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has entered the game.
The wolf has entered the game.

<<24>>
```

</details>

#### Lodestar

Same on both (25 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Third the Overlord is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
The wolf has entered the game.
You have no unread notes.

<<26>>
```

</details>

### Step 200: `Lodestar: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<26>>
```

</details>

### Step 201: `Lodestar: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<26>>
```

</details>

### Step 202: `Lodestar: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (15 lines).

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
(Charmed) A large, trained wolf is here.
Third the Overlord is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<26>>
```

</details>

### Step 203: `Lodestar: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text
Lodestar's group:
[20 War] Lodestar           26/ 240 hp  102/ 138 mana   58/ 214 mv 20000 xp
[12 Mob] The wolf          103/ 103 hp  100/ 100 mana   50/ 100 mv     0 xp

<<26>>
```

</details>

### Step 204: `Lodestar: look rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar looks at the wolf.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Lodestar looks at the wolf.

<<24>>
```

</details>

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text
The wolf looks like a strong, fearless fighter.
A neck tag says 'I belong to Lodestar'.
The wolf is in excellent condition.

<<26>>
```

</details>

### Step 205: `Harnessimp: stat mob rover`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (30 lines).

<details><summary>output</summary>

```text
Name: wolf pet rover
Vnum: 3094  Format: new  Race: wolf  Group: 0  Sex: female  Room: 3001
Count: 2  Killed: 0
Str: 13(17)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 103/103  Mana: 100/100  Move: 50/100  Practices: 0
Lv: 12  Class: mobile  Align: 350  Gold: 7  Silver: 3  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 17  Dam: 11  Saves: -5  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by detect_hidden charm dark_vision
Master: Lodestar  Leader: Lodestar  Pet: (none)
Short description: the wolf
Long  description: A large, trained wolf is here.
Spell: 'armor' modifies armor class by -20 for 24 hours with bits none, level 45.
Spell: 'giant strength' modifies strength by 4 for 45 hours with bits none, level 45.
Spell: 'frenzy' modifies hit roll by 7 for 15 hours with bits none, level 45.
Spell: 'frenzy' modifies damage roll by 7 for 15 hours with bits none, level 45.
Spell: 'frenzy' modifies armor class by 30 for 15 hours with bits none, level 45.
Spell: 'bless' modifies hit roll by 5 for 51 hours with bits none, level 45.
Spell: 'bless' modifies save vs spell by -5 for 51 hours with bits none, level 45.

<<20>>
```

</details>

### Step 206: `Lodestar: order rover sit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wolf sits down on the ground.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf sits down on the ground.

<<24>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf sits down on the ground.
Ok.

<<26>>
```

</details>

### Step 207: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 208: `Lodestar: order rover stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf stands up.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf stands up.

<<24>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf stands up.
Ok.

<<26>>
```

</details>

### Step 209: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 210: `Lodestar: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar leaves north.
The wolf leaves north.

<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar leaves north.
The wolf leaves north.

<<24>>
```

</details>

#### Lodestar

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
(White Aura) A healer is here, selling spells.
The wolf has arrived.

<<26>>
```

</details>

### Step 211: `Lodestar: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 212: `Lodestar: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has arrived.
The wolf has arrived.

<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has arrived.
The wolf has arrived.

<<24>>
```

</details>

#### Lodestar

Same on both (15 lines).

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
Third the Overlord is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
The wolf has arrived.

<<26>>
```

</details>

### Step 213: `Lodestar: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<26>>
```

</details>

### Step 214: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2561, port 2561.
RNG trace: 2561 draws in 2298 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 215: `Harnessimp: rngseed 154008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 216: `Lodestar: order rover south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<26>>
```

</details>

### Step 217: `Lodestar: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<32>>
```

</details>

### Step 218: `Lodestar: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has left the game.
The wolf slowly fades away.

<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has left the game.
The wolf slowly fades away.

<<31>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
The wolf stops following you.
[connection closed]

```

</details>

### Step 219: `login Lodestar`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Lodestar: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has entered the game.
The wolf has entered the game.

<<20>>
```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text

Lodestar has entered the game.
The wolf has entered the game.

<<31>>
```

</details>

#### Lodestar

Same on both (25 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Third the Overlord is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
The wolf has entered the game.
You have no unread notes.

<<32>>
```

</details>

### Step 220: `Lodestar: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<32>>
```

</details>

### Step 221: `Lodestar: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<32>>
```

</details>

### Step 222: `Lodestar: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (15 lines).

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
(Charmed) A large, trained wolf is here.
Third the Overlord is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<32>>
```

</details>

### Step 223: `Third: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Third has left the game.
The eagle slowly fades away.

<<20>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
The eagle stops following you.
[connection closed]

```

</details>

#### Lodestar

Same on both (5 lines).

<details><summary>output</summary>

```text

Third has left the game.
The eagle slowly fades away.

<<32>>
```

</details>

### Step 224: `login Third`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Third: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Third has entered the game.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Third has entered the game.

<<32>>
```

</details>

#### Third

Same on both (25 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
(Charmed) A large, trained wolf is here.
Lodestar the Knight is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
You have no unread notes.

<<31>>
```

</details>

### Step 225: `Third: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<31>>
```

</details>

### Step 226: `Third: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<31>>
```

</details>

### Step 227: `Third: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (15 lines).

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
(Charmed) A large, trained wolf is here.
Lodestar the Knight is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<31>>
```

</details>

### Step 228: `Third: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text
Third's group:
[30 War] Third              31/ 332 hp  104/ 158 mana  142/ 274 mv 30000 xp

<<31>>
```

</details>

### Step 229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 531, port 531.
RNG trace: 531 draws in 468 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 230: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<32>>
```

</details>

### Step 231: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<32>>
```

</details>

### Step 232: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<31>>
```

</details>

### Step 233: `Harnessimp: rngseed 154009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 154009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 234: `Harnessimp: goto 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
A cityguard stands here.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<32>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<31>>
```

</details>

### Step 235: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 236: `Harnessimp: load mob 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 237: `Harnessimp: flag mob janitor act + sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 238: `Harnessimp: flag mob janitor aff + charm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 239: `Harnessimp: load obj 3129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 240: `Harnessimp: drop cuffs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of hand cuffs.

<<20>>
```

</details>

### Step 241: `Harnessimp: load obj 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 242: `Harnessimp: drop bottle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bottle of beer.

<<20>>
```

</details>

### Step 243: `step 160`

Passes: stock 160, port 160 (ran 160).

No output.

### Step 244: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<32>>
```

</details>

### Step 245: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<32>>
```

</details>

### Step 246: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<31>>
```

</details>

### Step 247: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2622, port 2622.
RNG trace: 2622 draws in 2383 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 248: `step 160`

Passes: stock 160, port 160 (ran 160).

No output.

### Step 249: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<38>>
```

</details>

### Step 250: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<38>>
```

</details>

### Step 251: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<38>>
```

</details>

### Step 252: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5008, port 5008.
RNG trace: 2386 draws in 2155 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 253: `step 160`

Passes: stock 160, port 160 (ran 160).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<20>>
```

</details>

#### Friend

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<44>>
```

</details>

### Step 254: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<44>>
```

</details>

### Step 255: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<44>>
```

</details>

### Step 256: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<45>>
```

</details>

### Step 257: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7390, port 7390.
RNG trace: 2614 draws in 2371 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 258: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
     A beer bottle has been left here.
     A pair of hand cuffs has been left here.
(Charmed) A janitor is walking around, cleaning up.

<<20>>
```

</details>

### Step 259: `Harnessimp: stat mob janitor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: janitor
Vnum: 3061  Format: new  Race: human  Group: 0  Sex: female  Room: 3014
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 21/21  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 900  Gold: 0  Silver: 6  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by charm
Master: (none)  Leader: (none)  Pet: (none)
Short description: the janitor
Long  description: A janitor is walking around, cleaning up.
Mobile has special procedure spec_janitor.

<<20>>
```

</details>

### Step 260: `Harnessimp: flag mob janitor aff - charm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 261: `step 80`

Passes: stock 80, port 80 (ran 80).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The janitor picks up some trash.

<<20>>
The janitor picks up some trash.

<<20>>
```

</details>

### Step 262: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<44>>
```

</details>

### Step 263: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<44>>
```

</details>

### Step 264: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<45>>
```

</details>

### Step 265: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8791, port 8791.
RNG trace: 1169 draws in 1075 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 266: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 267: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<44>>
```

</details>

### Step 268: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<44>>
```

</details>

### Step 269: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<45>>
```

</details>

### Step 270: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9969, port 9969.
RNG trace: 1178 draws in 1074 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 271: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 272: `Lodestar: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lodestar

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 273: `Friend: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Friend

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 274: `Third: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (2 lines).

<details><summary>output</summary>

```text

<<52>>
```

</details>

### Step 275: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11220, port 11220.
RNG trace: 1251 draws in 1095 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 276: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
A janitor is walking around, cleaning up.

<<20>>
```

</details>

### Step 277: `Harnessimp: stat mob janitor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: janitor
Vnum: 3061  Format: new  Race: human  Group: 0  Sex: female  Room: 3014
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 21/21  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 900  Gold: 0  Silver: 6  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 5
Act: npc sentinel stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the janitor
Long  description: A janitor is walking around, cleaning up.
Mobile has special procedure spec_janitor.

<<20>>
```

</details>

### Step 278: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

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
Third the Overlord is here.
(Charmed) A large, trained wolf is here.
Lodestar the Knight is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Lodestar

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<50>>
```

</details>

#### Third

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<52>>
```

</details>

### Step 279: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 965 draws in 867 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
