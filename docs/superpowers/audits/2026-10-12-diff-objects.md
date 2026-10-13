# Differential run: `objects`

| | |
|---|---|
| Scenario | `objects` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 969ea3d |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 719 |
| Steps | 736, 1136 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Holder | 13 / 13 |  | telnet |
| 7 | Holder: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Taker | 13 / 13 |  | telnet |
| 9 | Taker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 152000 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Holder: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Taker: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: advance Holder 10 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: transfer Holder 2 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: advance Taker 30 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: transfer Taker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 143 / 143 | same |
| 21 | Harnessimp: rngseed 152001 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Holder: get | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Holder: get nothing | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Holder: get all | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Holder: get all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Holder: drop | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Holder: drop nothing | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Holder: drop all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: load obj 3030 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: drop torch | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: drop bag | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: load obj 3135 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: load obj 3134 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Holder: look | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Holder: get bread | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Holder: get 2.bread | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Holder: get all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Holder: get fountain | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Holder: get all | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Holder: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Holder: drop all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Holder: get all.nothing | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Holder: drop all.nothing | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Holder: take all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Holder: get bench | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Holder: sit bench | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Taker: get bench | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Taker: get all | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Holder: stand | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: load obj 3050 | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: drop raft | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: load obj 3050 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: drop raft | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: load obj 3050 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: drop raft | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Holder: get all.raft | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 54 / 54 | same |
| 68 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Taker: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: rngseed 152002 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: set char Holder gold 100 | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: set char Holder silver 50 | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Holder: drop 10 gold | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Holder: drop 5 silver | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Holder: look | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Holder: drop 3 gold | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Holder: drop 1 coin | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Holder: drop 1 gold | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Holder: look | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Holder: drop 2000 gold | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Holder: drop 2000 silver | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Holder: drop 0 silver | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Holder: drop -5 silver | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Holder: drop 5 bananas | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Holder: drop 5 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Holder: get gold | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Holder: look | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Holder: get all | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Holder: worth | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Holder: give 5 gold Taker | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Holder: give 3 silver Taker | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Holder: give 1 coin Taker | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Holder: give 1000 gold Taker | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Holder: give 5 coins | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Holder: give 5 gold | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Holder: give 5 gold nobody | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Holder: give 0 gold Taker | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Holder: give 5 bananas Taker | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Taker: worth | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: load obj 3136 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: drop coins | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Holder: get coins | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Taker: follow Holder | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Holder: group Taker | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Holder: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: load obj 3136 | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: drop coins | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Holder: get coins | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Holder: drop 7 gold | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Holder: get gold | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Holder: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Taker: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: load obj 3132 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: drop coins | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Holder: get all | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Holder: worth | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: flag mob beggar act + changer | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Holder: give 5 gold beggar | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Holder: give 150 silver beggar | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Holder: give 50 silver beggar | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Holder: worth | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: stat mob beggar | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 59 / 59 | same |
| 134 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Taker: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: rngseed 152003 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: give bag Holder | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: give box Holder | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: load obj 3030 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: give torch Holder | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: load obj 3083 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: give potion Holder | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: load obj 3026 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: give axe Holder | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Holder: put | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Holder: put bread | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Holder: put bread nothing | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Holder: put bread torch | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Holder: put bag bag | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Holder: put axe box | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Holder: put bread bag | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Holder: put all.bread bag | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Holder: put box bag | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Holder: put bag box | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Holder: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Holder: examine bag | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Holder: look in box | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Holder: get box bag | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Holder: put potion box | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Holder: put box bag | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Holder: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Holder: get all bag | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Holder: get all.bread bag | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Holder: get bread bag | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Holder: get all nothing | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Holder: get bread torch | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Holder: get bread nothing | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Holder: put all bag | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Holder: put all.nothing bag | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Holder: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Holder: drop bag | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Holder: get all bag | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Holder: get bag | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Holder: open bag | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Holder: close bag | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Holder: lock bag | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Holder: unlock bag | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Holder: pick bag | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Holder: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 195 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: load obj 1364 | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: give pouch Holder | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: load obj 2319 | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: give girdle Holder | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: give small Holder | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: load obj 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: give small Holder | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Holder: put small leather | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Holder: put small girdle | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Holder: put leather girdle | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Holder: look in girdle | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Holder: look in leather | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Holder: get leather girdle | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: load obj 3130 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Holder: look in desk | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Holder: get all desk | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Holder: put bread desk | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Holder: open desk | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Holder: unlock desk | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Holder: pick desk | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Holder: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 220 | Harnessimp: load obj 3122 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: give key Holder | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Holder: unlock desk | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Holder: unlock desk | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Holder: open desk | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Holder: open desk | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Holder: put bread desk | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Holder: look in desk | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Holder: close desk | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Holder: close desk | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Holder: lock desk | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Holder: lock desk | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Holder: open desk | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Holder: unlock desk | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Holder: open desk | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Holder: get bread desk | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Holder: close desk | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Holder: lock desk | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: set skill Taker 'pick lock' 100 | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Taker: pick | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Taker: pick nothing | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 243 | Holder: drop bag | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Taker: pick bag | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 246 | Taker: pick desk | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 248 | Taker: pick torch | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 250 | Harnessimp: load obj 3131 | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: set obj safe v1 13 | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Taker: pick safe | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 254 | Taker: pick safe | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 256 | Taker: open safe | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Taker: look in safe | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: set obj safe v2 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Taker: close safe | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Taker: pick safe | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 262 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: set char cityguard level 40 | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Taker: pick safe | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Taker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 266 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 316 / 316 | same |
| 268 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: rngseed 152004 | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: give cap Holder | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: load obj 3063 | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: give boots Holder | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: load obj 3064 | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: give gloves Holder | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: load obj 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: give sleeves Holder | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: load obj 3062 | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: give pants Holder | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: load obj 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: give jerkin Holder | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: load obj 3053 | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: give belt Holder | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: load obj 3052 | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: give bracer Holder | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: load obj 3052 | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: give bracer Holder | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: load obj 3052 | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: give bracer Holder | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: give ring Holder | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: give ring Holder | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: give ring Holder | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: load obj 1509 | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: give necklace Holder | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: load obj 1509 | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: give necklace Holder | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: load obj 1509 | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: give necklace Holder | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: load obj 3361 | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: give cape Holder | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: give wand Holder | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: load obj 3026 | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: give axe Holder | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: load obj 3124 | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: give long Holder | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Holder: remove all | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Holder: wear | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Holder: wear nothing | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Holder: remove | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Holder: remove nothing | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Holder: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Holder: wear ring | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Holder: wear necklace | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Holder: wear bracer | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Holder: wield axe | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Holder: remove shield | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Holder: wield axe | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Holder: wear shield | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Holder: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Holder: wear long | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Holder: wield long | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Holder: remove cap | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Holder: remove cap | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Holder: wear cap | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Holder: remove axe | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Holder: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Holder: wear shield | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: load obj 3025 | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: set obj hand weight 500 | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: give hand Holder | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Holder: wield hand | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: load obj 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: set obj girdle extra 4096 | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: give girdle Holder | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Holder: wear girdle | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Holder: remove girdle | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: load obj 3067 | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: set obj cap extra 2048 | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: give cap Holder | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Holder: wear cap | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Holder: look | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 131 / 131 | same |
| 358 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: rngseed 152005 | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: load obj 7704 | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: give amulet Holder | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Holder: give | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Holder: give bread | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Holder: give bread nobody | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Holder: give nothing Taker | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Holder: give bread Taker | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Holder: give amulet Taker | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Holder: give bread self | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Holder: give bread beggar | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Holder: give all Taker | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: set skill Harnessimp all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: set char Harnessimp mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: restore Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: cast invisibility box | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 390 | Harnessimp: give box Taker | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 76 / 76 | same |
| 393 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Taker: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: stat mob beggar | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: rngseed 152006 | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: load obj 3135 | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: load obj 3030 | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: drop torch | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: load obj 3349 | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: drop long | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Holder: sacrifice | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Holder: sacrifice Holder | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Holder: sacrifice nothing | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Holder: sacrifice fountain | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Holder: sacrifice bread | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Holder: junk torch | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Holder: worth | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Taker: follow Holder | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Holder: group Taker | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Holder: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Holder: tap ring | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Holder: sacrifice long | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Holder: worth | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Taker: worth | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Holder: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Taker: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24 / 24 | same |
| 432 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Taker: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: rngseed 152007 | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: set char Holder full 0 | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: set char Holder thirst 0 | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: set char Holder hunger 0 | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: set char Holder drunk 0 | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: load obj 3135 | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: load obj 3138 | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: give skin Holder | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: load obj 3602 | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: give brandy Holder | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: load obj 3100 | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: give tea Holder | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: load obj 3003 | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: give firebreather Holder | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: load obj 9225 | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: give dust Holder | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: load obj 7723 | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: give mint Holder | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Holder: eat | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Holder: eat nothing | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Holder: eat skin | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Holder: eat bread | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Holder: eat dust | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Holder: eat mint | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: set char Holder full 30 | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Holder: eat bread | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Holder: eat bread | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Holder: eat bread | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: set char Holder full 0 | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Holder: drink | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Holder: drink fountain | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Holder: drink skin | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Holder: drink brandy | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Holder: drink tea | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Holder: drink nothing | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Holder: drink bread | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Holder: drink firebreather | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Holder: drink firebreather | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Holder: drink firebreather | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: set char Holder drunk 0 | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: set char Holder full 46 | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Holder: drink skin | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: set char Holder full 0 | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: set char Holder thirst 47 | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Holder: drink skin | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: set char Holder thirst 0 | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Holder: fill | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Holder: fill nothing | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Holder: fill bread | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Holder: fill skin | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Holder: fill skin | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Holder: fill tea | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Holder: pour | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Holder: pour nothing | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Holder: pour bread out | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Holder: pour tea out | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Holder: pour tea out | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Holder: fill tea | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Holder: pour skin brandy | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Holder: pour brandy skin | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Holder: pour skin skin | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Holder: pour skin Taker | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Holder: drink brandy | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: load obj 3102 | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: set obj cup wear 16385 | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: give cup Taker | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Taker: hold cup | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Holder: pour skin Taker | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Taker: remove cup | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Taker: drop cup | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: load obj 3100 | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: set obj tea wear 16385 | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: give tea Taker | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Taker: hold tea | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Holder: pour skin Taker | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Taker: drink tea | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Taker: remove tea | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: load obj 3602 | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: set obj brandy wear 16385 | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: give brandy Taker | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Taker: hold brandy | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Holder: pour skin Taker | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Taker: drink brandy | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: set char Holder full 0 | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: set char Holder thirst 0 | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: set char Holder drunk 0 | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: set obj bread v3 1 | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Holder: eat bread | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: load obj 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: set obj bottle v3 1 | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: give bottle Holder | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Holder: drink bottle | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Holder: affects | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 144 / 144 | same |
| 548 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Taker: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: restore Holder | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: rngseed 152008 | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: load obj 3083 | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: give potion Holder | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: load obj 3082 | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: give divine Holder | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: give scroll Holder | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: give scroll Holder | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: give scroll Holder | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: load obj 3042 | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: give scroll Holder | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: give wand Holder | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: give figurine Holder | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: load obj 3138 | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: give skin Holder | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: set char beggar hp 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: restore beggar | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Holder: quaff | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Holder: quaff nothing | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Holder: quaff skin | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Holder: quaff divine | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Holder: quaff light | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Holder: recite | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Holder: recite nothing | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Holder: recite skin | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Holder: recite recall | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Holder: recite identify | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Holder: recite identify skin | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Holder: zap | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Holder: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Holder: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Holder: zap | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Holder: zap nothing | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Holder: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Holder: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Holder: wait_out | 25 (prompt) / 25 (prompt) |  | same |
| 606 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: set skill Holder scrolls 100 | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: set skill Holder staves 100 | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: set skill Holder wands 100 | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Holder: recite identify | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Holder: recite identify skin | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Holder: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Holder: wait_out | 7 (prompt) / 7 (prompt) |  | same |
| 615 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Holder: wait_out | 17 (prompt) / 17 (prompt) |  | same |
| 617 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: set obj wand v2 1 | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: give wand Holder | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Holder: remove wand | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Holder: hold wand | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Holder: zap beggar | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Holder: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 624 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Holder: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 626 | Holder: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Holder: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Holder: wait_out | 25 (prompt) / 25 (prompt) |  | same |
| 629 | Harnessimp: load obj 1373 | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: set obj figurine v2 1 | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: give figurine Holder | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Holder: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Holder: hold figurine | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Holder: brandish | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Holder: wait_out | 25 (prompt) / 25 (prompt) |  | same |
| 636 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 362 / 362 | same |
| 638 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: stat char beggar | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Holder: remove figurine | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: rngseed 152009 | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: transfer Holder 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: transfer Taker 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: goto 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: load obj 3083 | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: give potion Holder | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: load obj 3124 | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: give long Taker | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: load obj 3030 | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: give torch Holder | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Holder: look in pit | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Holder: put bread pit | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Holder: put all.bread pit | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Holder: put torch pit | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Holder: look in pit | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Holder: get all pit | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Holder: get all.bread pit | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Holder: get bread pit | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: stat obj torch | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Taker: put long pit | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Holder: get long pit | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Holder: get torch pit | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: stat obj torch | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Holder: put potion pit | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Holder: get pit | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Holder: sacrifice pit | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 228 / 228 | same |
| 679 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Taker: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: transfer Holder 2 | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: transfer Taker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: rngseed 152010 | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: give bag Holder | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: give box Holder | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: load obj 3083 | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: give potion Holder | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: give cap Holder | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: load obj 3030 | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: give torch Holder | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Holder: put bread box | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Holder: put potion box | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Holder: put box bag | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Holder: wear cap | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Holder: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Holder: save | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Holder: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 718 | Holder: quit | 1 (closed) / 1 (closed) |  | same |
| 719 | login Holder | 5 / 5 |  | telnet |
| 720 | Holder: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Holder: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Holder: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Holder: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Holder: get box bag | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Holder: look in box | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Holder: worth | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 491 / 491 | same |
| 730 | Harnessimp: transfer Holder 2 | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Holder: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Taker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 736 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Holder`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Holder: stock WILL ECHO after 'Give me a password for Holder: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Holder: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder has entered the game.

<<20>>
```

</details>

#### Holder

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Holder (Y/N)? New character.
Give me a password for Holder:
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

### Step 7: `Holder: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Taker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Taker: stock WILL ECHO after 'Give me a password for Taker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Taker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker has entered the game.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker has entered the game.

<<20>>
```

</details>

#### Taker

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Taker (Y/N)? New character.
Give me a password for Taker:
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
Holder the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Taker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessimp: rngseed 152000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 11: `Harnessimp: goto 2`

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

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 12: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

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

### Step 14: `Holder: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 15: `Taker: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 16: `Harnessimp: advance Holder 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 17: `Harnessimp: transfer Holder 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Holder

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

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 18: `Harnessimp: advance Taker 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<20>>
```

</details>

### Step 19: `Harnessimp: transfer Taker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Taker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker arrives from a puff of smoke.

<<20>>
```

</details>

#### Taker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Holder the Combatant is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 20: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 143, port 143.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 21: `Harnessimp: rngseed 152001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 22: `Holder: get`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Get what?

<<20>>
```

</details>

### Step 23: `Holder: get nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 24: `Holder: get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see nothing here.

<<20>>
```

</details>

### Step 25: `Holder: get all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no bread here.

<<20>>
```

</details>

### Step 26: `Holder: drop`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Drop what?

<<20>>
```

</details>

### Step 27: `Holder: drop nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 28: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of the city of Midgaard.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a map of the city of Midgaard.

<<20>>
```

</details>

### Step 29: `Holder: drop all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying any bread.

<<20>>
```

</details>

### Step 30: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 31: `Harnessimp: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<20>>
```

</details>

### Step 32: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 33: `Harnessimp: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<20>>
```

</details>

### Step 34: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 35: `Harnessimp: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<20>>
```

</details>

### Step 36: `Harnessimp: load obj 3030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<20>>
```

</details>

### Step 37: `Harnessimp: drop torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a torch.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a torch.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a torch.

<<20>>
```

</details>

### Step 38: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 39: `Harnessimp: drop bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bag.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

### Step 40: `Harnessimp: load obj 3135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<20>>
```

</details>

### Step 41: `Harnessimp: load obj 3134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the Bench!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the Bench!

<<20>>
```

</details>

### Step 42: `Holder: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (15 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A white-painted wooden bench is standing here.
     A small white fountain gushes forth here.
     A small bag.
     A large torch.
( 3) A loaf of bread is here. It doesn't look too stale.
     A rolled up map is here.
Taker the Master of Touch is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 43: `Holder: get bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread.

<<20>>
```

</details>

### Step 44: `Holder: get 2.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread.

<<20>>
```

</details>

### Step 45: `Holder: get all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread.

<<20>>
```

</details>

### Step 46: `Holder: get fountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't take that.

<<20>>
```

</details>

### Step 47: `Holder: get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gets a bag.
Holder gets a torch.
Holder gets a map of the city of Midgaard.

<<20>>
```

</details>

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You can't take that.
You can't take that.
You get a bag.
You get a torch.
You get a map of the city of Midgaard.

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gets a bag.
Holder gets a torch.
Holder gets a map of the city of Midgaard.

<<20>>
```

</details>

### Step 48: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard
     a torch
     a bag
( 3) a bread

<<20>>
```

</details>

### Step 49: `Holder: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bread.

<<20>>
```

</details>

### Step 50: `Holder: drop all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder drops a bread.
Holder drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a bread.
You drop a bread.

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder drops a bread.
Holder drops a bread.

<<20>>
```

</details>

### Step 51: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder drops a map of the city of Midgaard.
Holder drops a torch.
Holder drops a bag.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You drop a map of the city of Midgaard.
You drop a torch.
You drop a bag.

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder drops a map of the city of Midgaard.
Holder drops a torch.
Holder drops a bag.

<<20>>
```

</details>

### Step 52: `Holder: get all.nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 53: `Holder: drop all.nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying any nothing.

<<20>>
```

</details>

### Step 54: `Holder: take all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gets a bread.
Holder gets a bread.
Holder gets a bread.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You get a bread.
You get a bread.
You get a bread.

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gets a bread.
Holder gets a bread.
Holder gets a bread.

<<20>>
```

</details>

### Step 55: `Holder: get bench`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't take that.

<<20>>
```

</details>

### Step 56: `Holder: sit bench`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't sit on that.

<<20>>
```

</details>

### Step 57: `Taker: get bench`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't take that.

<<20>>
```

</details>

### Step 58: `Taker: get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Taker gets a bag.
Taker gets a torch.
Taker gets a map of the city of Midgaard.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text

Taker gets a bag.
Taker gets a torch.
Taker gets a map of the city of Midgaard.

<<20>>
```

</details>

#### Taker

Same on both (7 lines).

<details><summary>output</summary>

```text
You get a bag.
You get a torch.
You get a map of the city of Midgaard.
You can't take that.
You can't take that.

<<20>>
```

</details>

### Step 59: `Holder: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 60: `Harnessimp: load obj 3050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

### Step 61: `Harnessimp: drop raft`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a raft.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a raft.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a raft.

<<20>>
```

</details>

### Step 62: `Harnessimp: load obj 3050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

### Step 63: `Harnessimp: drop raft`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a raft.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a raft.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a raft.

<<20>>
```

</details>

### Step 64: `Harnessimp: load obj 3050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

### Step 65: `Harnessimp: drop raft`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a raft.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a raft.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a raft.

<<20>>
```

</details>

### Step 66: `Holder: get all.raft`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder gets a raft.
Holder gets a raft.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You get a raft.
You get a raft.
Raft: you can't carry that much weight.

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder gets a raft.
Holder gets a raft.

<<20>>
```

</details>

### Step 67: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 54, port 54.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 68: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/121  Mana: 100/118  Move: 100/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 9  Carry weight: 166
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

### Step 69: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
( 2) a raft
( 3) a bread

<<20>>
```

</details>

### Step 70: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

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

### Step 71: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 20/281  Mana: 100/158  Move: 100/274  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 7  Carry weight: 17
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

### Step 72: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text
You are carrying:
( 2) a map of the city of Midgaard
     a torch
     a bag

<<20>>
```

</details>

### Step 73: `Taker: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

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

### Step 74: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Holder drops a raft.
Holder drops a raft.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You drop a raft.
You drop a raft.
You drop a bread.
You drop a bread.
You drop a bread.

<<20>>
```

</details>

#### Taker

Same on both (8 lines).

<details><summary>output</summary>

```text

Holder drops a raft.
Holder drops a raft.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.

<<20>>
```

</details>

### Step 75: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Taker drops a map of the city of Midgaard.
Taker drops a torch.
Taker drops a bag.
Taker drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
Taker drops a map of the city of Midgaard.
Taker drops a torch.
Taker drops a bag.
Taker drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text
You drop a map of the city of Midgaard.
You drop a torch.
You drop a bag.
You drop a map of the city of Midgaard.

<<20>>
```

</details>

### Step 76: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 77: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 78: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 79: `Harnessimp: rngseed 152002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 80: `Harnessimp: set char Holder gold 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 81: `Harnessimp: set char Holder silver 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 82: `Holder: drop 10 gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder drops some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
OK.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

### Step 83: `Holder: drop 5 silver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
OK.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

### Step 84: `Holder: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A pile of coins.
Taker the Master of Touch is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 85: `Holder: drop 3 gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
OK.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

### Step 86: `Holder: drop 1 coin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
OK.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

### Step 87: `Holder: drop 1 gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
OK.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

### Step 88: `Holder: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A pile of coins.
Taker the Master of Touch is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 89: `Holder: drop 2000 gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't have that much gold.

<<20>>
```

</details>

### Step 90: `Holder: drop 2000 silver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't have that much silver.

<<20>>
```

</details>

### Step 91: `Holder: drop 0 silver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Sorry, you can't do that.

<<20>>
```

</details>

### Step 92: `Holder: drop -5 silver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Sorry, you can't do that.

<<20>>
```

</details>

### Step 93: `Holder: drop 5 bananas`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Sorry, you can't do that.

<<20>>
```

</details>

### Step 94: `Holder: drop 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Sorry, you can't do that.

<<20>>
```

</details>

### Step 95: `Holder: get gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets 6 silver coins and 14 gold coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get 6 silver coins and 14 gold coins.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets 6 silver coins and 14 gold coins.

<<20>>
```

</details>

### Step 96: `Holder: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Taker the Master of Touch is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 97: `Holder: get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see nothing here.

<<20>>
```

</details>

### Step 98: `Holder: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 100 gold, 50 silver, and 10000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 99: `Holder: give 5 gold Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives Taker some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You give Taker 5 gold.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives you 5 gold.

<<20>>
```

</details>

### Step 100: `Holder: give 3 silver Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives Taker some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You give Taker 3 silver.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives you 3 silver.

<<20>>
```

</details>

### Step 101: `Holder: give 1 coin Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives Taker some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You give Taker 1 silver.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives you 1 silver.

<<20>>
```

</details>

### Step 102: `Holder: give 1000 gold Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You haven't got that much.

<<20>>
```

</details>

### Step 103: `Holder: give 5 coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Give what to whom?

<<20>>
```

</details>

### Step 104: `Holder: give 5 gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Give what to whom?

<<20>>
```

</details>

### Step 105: `Holder: give 5 gold nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 106: `Holder: give 0 gold Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Sorry, you can't do that.

<<20>>
```

</details>

### Step 107: `Holder: give 5 bananas Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Sorry, you can't do that.

<<20>>
```

</details>

### Step 108: `Taker: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 5 gold, 4 silver, and 30000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 109: `Harnessimp: load obj 3136`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small pile of coins!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small pile of coins!

<<20>>
```

</details>

### Step 110: `Harnessimp: drop coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small pile of coins.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a small pile of coins.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a small pile of coins.

<<20>>
```

</details>

### Step 111: `Holder: get coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder gets a small pile of coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a small pile of coins.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a small pile of coins.

<<20>>
```

</details>

### Step 112: `Taker: follow Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker now follows you.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Holder.

<<20>>
```

</details>

### Step 113: `Holder: group Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker joins Holder's group.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker joins your group.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Holder's group.

<<20>>
```

</details>

### Step 114: `Holder: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 115: `Harnessimp: load obj 3136`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small pile of coins!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small pile of coins!

<<20>>
```

</details>

### Step 116: `Harnessimp: drop coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small pile of coins.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a small pile of coins.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a small pile of coins.

<<20>>
```

</details>

### Step 117: `Holder: get coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder gets a small pile of coins.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You get a small pile of coins.
You split 20 silver coins. Your share is 10 silver.

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder gets a small pile of coins.
Holder splits 20 silver coins. Your share is 10 silver.

<<20>>
```

</details>

### Step 118: `Holder: drop 7 gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
OK.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops some coins.

<<20>>
```

</details>

### Step 119: `Holder: get gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets 7 gold coins.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You get 7 gold coins.
You split 7 gold coins. Your share is 4 gold.

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder gets 7 gold coins.
Holder splits 7 gold coins. Your share is 3 gold.

<<20>>
```

</details>

### Step 120: `Holder: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 121: `Taker: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker stops following you.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Holder.

<<20>>
```

</details>

### Step 122: `Harnessimp: load obj 3132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the silver coins!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the silver coins!

<<20>>
```

</details>

### Step 123: `Harnessimp: drop coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the silver coins.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops the silver coins.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops the silver coins.

<<20>>
```

</details>

### Step 124: `Holder: get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder gets the silver coins.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get the silver coins.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets the silver coins.

<<20>>
```

</details>

### Step 125: `Holder: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 92 gold, 1076 silver, and 10000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 126: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

### Step 127: `Harnessimp: flag mob beggar act + changer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 128: `Holder: give 5 gold beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder gives the beggar some coins.
The beggar gives Holder some coins.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You give the beggar 5 gold.
The beggar gives you 475 silver.
The beggar tells you 'Thank you, come again.'

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder gives the beggar some coins.
The beggar gives Holder some coins.

<<20>>
```

</details>

### Step 129: `Holder: give 150 silver beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gives the beggar some coins.
The beggar gives Holder some coins.
The beggar gives Holder some coins.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
You give the beggar 150 silver.
The beggar gives you 1 gold.
The beggar gives you 42 silver.
The beggar tells you 'Thank you, come again.'

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gives the beggar some coins.
The beggar gives Holder some coins.
The beggar gives Holder some coins.

<<20>>
```

</details>

### Step 130: `Holder: give 50 silver beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder gives the beggar some coins.
The beggar gives Holder some coins.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You give the beggar 50 silver.
The beggar tells you 'I'm sorry, you did not give me enough to change.'
The beggar gives you 50 silver.

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder gives the beggar some coins.
The beggar gives Holder some coins.

<<20>>
```

</details>

### Step 131: `Holder: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 88 gold, 1443 silver, and 10000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 132: `Harnessimp: stat mob beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 19/19  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 400  Gold: 4  Silver: 108  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel changer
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

### Step 133: `Harnessimp: rngstat`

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

### Step 134: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/121  Mana: 100/118  Move: 100/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1443  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 4  Carry weight: 30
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

### Step 135: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     Nothing.

<<20>>
```

</details>

### Step 136: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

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

### Step 137: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 20/281  Mana: 100/158  Move: 100/274  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 8  Silver: 14  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 138: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     Nothing.

<<20>>
```

</details>

### Step 139: `Taker: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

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

### Step 140: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<20>>
```

</details>

### Step 141: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<20>>
```

</details>

### Step 142: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 143: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 144: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 145: `Harnessimp: rngseed 152003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 146: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 147: `Harnessimp: give bag Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bag to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bag to Holder.

<<20>>
```

</details>

### Step 148: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<20>>
```

</details>

### Step 149: `Harnessimp: give box Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a box to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a box.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a box to Holder.

<<20>>
```

</details>

### Step 150: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 151: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<20>>
```

</details>

### Step 152: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 153: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<20>>
```

</details>

### Step 154: `Harnessimp: load obj 3030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<20>>
```

</details>

### Step 155: `Harnessimp: give torch Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a torch to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a torch.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a torch to Holder.

<<20>>
```

</details>

### Step 156: `Harnessimp: load obj 3083`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<20>>
```

</details>

### Step 157: `Harnessimp: give potion Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a potion of cure light wounds to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a potion of cure light wounds.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a potion of cure light wounds to Holder.

<<20>>
```

</details>

### Step 158: `Harnessimp: load obj 3026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a battle axe!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a battle axe!

<<20>>
```

</details>

### Step 159: `Harnessimp: give axe Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a battle axe to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a battle axe.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a battle axe to Holder.

<<20>>
```

</details>

### Step 160: `Holder: put`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Put what in what?

<<20>>
```

</details>

### Step 161: `Holder: put bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Put what in what?

<<20>>
```

</details>

### Step 162: `Holder: put bread nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 163: `Holder: put bread torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
That's not a container.

<<20>>
```

</details>

### Step 164: `Holder: put bag bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fold it into itself.

<<20>>
```

</details>

### Step 165: `Holder: put axe box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It won't fit.

<<20>>
```

</details>

### Step 166: `Holder: put bread bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in a bag.

<<20>>
```

</details>

### Step 167: `Holder: put all.bread bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in a bag.

<<20>>
```

</details>

### Step 168: `Holder: put box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a box in a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a box in a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a box in a bag.

<<20>>
```

</details>

### Step 169: `Holder: put bag box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no box here.

<<20>>
```

</details>

### Step 170: `Holder: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
A bag holds:
     a box
( 2) a bread

<<20>>
```

</details>

### Step 171: `Holder: examine bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
A small bag.
A bag holds:
     a box
( 2) a bread

<<20>>
```

</details>

### Step 172: `Holder: look in box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 173: `Holder: get box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a box from a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a box from a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a box from a bag.

<<20>>
```

</details>

### Step 174: `Holder: put potion box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a potion of cure light wounds in a box.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a potion of cure light wounds in a box.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a potion of cure light wounds in a box.

<<20>>
```

</details>

### Step 175: `Holder: put box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a box in a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a box in a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a box in a bag.

<<20>>
```

</details>

### Step 176: `Holder: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
A bag holds:
     a box
( 2) a bread

<<20>>
```

</details>

### Step 177: `Holder: get all bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gets a box from a bag.
Holder gets a bread from a bag.
Holder gets a bread from a bag.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You get a box from a bag.
You get a bread from a bag.
You get a bread from a bag.

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder gets a box from a bag.
Holder gets a bread from a bag.
Holder gets a bread from a bag.

<<20>>
```

</details>

### Step 178: `Holder: get all.bread bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see nothing like that in the bag.

<<20>>
```

</details>

### Step 179: `Holder: get bread bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see nothing like that in the bag.

<<20>>
```

</details>

### Step 180: `Holder: get all nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 181: `Holder: get bread torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
That's not a container.

<<20>>
```

</details>

### Step 182: `Holder: get bread nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 183: `Holder: put all bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Holder puts a bread in a bag.
Holder puts a bread in a bag.
Holder puts a box in a bag.
Holder puts a torch in a bag.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
You put a bread in a bag.
You put a bread in a bag.
You put a box in a bag.
You put a torch in a bag.

<<20>>
```

</details>

#### Taker

Same on both (7 lines).

<details><summary>output</summary>

```text

Holder puts a bread in a bag.
Holder puts a bread in a bag.
Holder puts a box in a bag.
Holder puts a torch in a bag.

<<20>>
```

</details>

### Step 184: `Holder: put all.nothing bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 185: `Holder: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
A bag holds:
     a torch
     a box
( 2) a bread

<<20>>
```

</details>

### Step 186: `Holder: drop bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bag.

<<20>>
```

</details>

### Step 187: `Holder: get all bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Holder gets a torch from a bag.
Holder gets a box from a bag.
Holder gets a bread from a bag.
Holder gets a bread from a bag.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
You get a torch from a bag.
You get a box from a bag.
You get a bread from a bag.
You get a bread from a bag.

<<20>>
```

</details>

#### Taker

Same on both (7 lines).

<details><summary>output</summary>

```text

Holder gets a torch from a bag.
Holder gets a box from a bag.
Holder gets a bread from a bag.
Holder gets a bread from a bag.

<<20>>
```

</details>

### Step 188: `Holder: get bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bag.

<<20>>
```

</details>

### Step 189: `Holder: open bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already open.

<<20>>
```

</details>

### Step 190: `Holder: close bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<20>>
```

</details>

### Step 191: `Holder: lock bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's not closed.

<<20>>
```

</details>

### Step 192: `Holder: unlock bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's not closed.

<<20>>
```

</details>

### Step 193: `Holder: pick bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 194: `Holder: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<25>>
```

</details>

### Step 195: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 25/121  Mana: 102/118  Move: 115/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1443  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 9  Carry weight: 47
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

### Step 196: `Harnessimp: load obj 1364`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather pouch!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather pouch!

<<27>>
```

</details>

### Step 197: `Harnessimp: give pouch Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather pouch to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather pouch.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather pouch to Holder.

<<27>>
```

</details>

### Step 198: `Harnessimp: load obj 2319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a girdle of many pouches!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a girdle of many pouches!

<<27>>
```

</details>

### Step 199: `Harnessimp: give girdle Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a girdle of many pouches to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a girdle of many pouches.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a girdle of many pouches to Holder.

<<27>>
```

</details>

### Step 200: `Harnessimp: load obj 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<27>>
```

</details>

### Step 201: `Harnessimp: give small Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small sword to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small sword.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to Holder.

<<27>>
```

</details>

### Step 202: `Harnessimp: load obj 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small sword!

<<27>>
```

</details>

### Step 203: `Harnessimp: give small Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small sword to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small sword.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small sword to Holder.

<<27>>
```

</details>

### Step 204: `Holder: put small leather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder puts a small sword in a leather pouch.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a small sword in a leather pouch.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a small sword in a leather pouch.

<<27>>
```

</details>

### Step 205: `Holder: put small girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a small sword in a girdle of many pouches.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a small sword in a girdle of many pouches.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a small sword in a girdle of many pouches.

<<27>>
```

</details>

### Step 206: `Holder: put leather girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You have a feeling that would be a bad idea.

<<25>>
```

</details>

### Step 207: `Holder: look in girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
A girdle of many pouches holds:
     a small sword

<<25>>
```

</details>

### Step 208: `Holder: look in leather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
A leather pouch holds:
     a small sword

<<25>>
```

</details>

### Step 209: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 25/121  Mana: 102/118  Move: 115/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1443  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 11  Carry weight: 56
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

### Step 210: `Holder: get leather girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
I see nothing like that in the girdle.

<<25>>
```

</details>

### Step 211: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 25/121  Mana: 102/118  Move: 115/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1443  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 11  Carry weight: 56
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

### Step 212: `Harnessimp: load obj 3130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the desk!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the desk!

<<27>>
```

</details>

### Step 213: `Holder: look in desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<25>>
```

</details>

### Step 214: `Holder: get all desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
The desk is closed.

<<25>>
```

</details>

### Step 215: `Holder: put bread desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
The desk is closed.

<<25>>
```

</details>

### Step 216: `Holder: open desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's locked.

<<25>>
```

</details>

### Step 217: `Holder: unlock desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You lack the key.

<<25>>
```

</details>

### Step 218: `Holder: pick desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<25>>
```

</details>

### Step 219: `Holder: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<25>>
```

</details>

### Step 220: `Harnessimp: load obj 3122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a key!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a key!

<<27>>
```

</details>

### Step 221: `Harnessimp: give key Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a key to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a key.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a key to Holder.

<<27>>
```

</details>

### Step 222: `Holder: unlock desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder unlocks the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You unlock the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder unlocks the desk.

<<27>>
```

</details>

### Step 223: `Holder: unlock desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already unlocked.

<<25>>
```

</details>

### Step 224: `Holder: open desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder opens the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You open the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder opens the desk.

<<27>>
```

</details>

### Step 225: `Holder: open desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already open.

<<25>>
```

</details>

### Step 226: `Holder: put bread desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in the desk.

<<27>>
```

</details>

### Step 227: `Holder: look in desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
The desk holds:
     a bread

<<25>>
```

</details>

### Step 228: `Holder: close desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder closes the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You close the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder closes the desk.

<<27>>
```

</details>

### Step 229: `Holder: close desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already closed.

<<25>>
```

</details>

### Step 230: `Holder: lock desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder locks the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You lock the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder locks the desk.

<<27>>
```

</details>

### Step 231: `Holder: lock desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already locked.

<<25>>
```

</details>

### Step 232: `Holder: open desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's locked.

<<25>>
```

</details>

### Step 233: `Holder: unlock desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder unlocks the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You unlock the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder unlocks the desk.

<<27>>
```

</details>

### Step 234: `Holder: open desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder opens the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You open the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder opens the desk.

<<27>>
```

</details>

### Step 235: `Holder: get bread desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread from the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bread from the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread from the desk.

<<27>>
```

</details>

### Step 236: `Holder: close desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder closes the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You close the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder closes the desk.

<<27>>
```

</details>

### Step 237: `Holder: lock desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder locks the desk.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You lock the desk.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder locks the desk.

<<27>>
```

</details>

### Step 238: `Harnessimp: set skill Taker 'pick lock' 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 239: `Taker: pick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Pick what?

<<27>>
```

</details>

### Step 240: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 241: `Taker: pick nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<27>>
```

</details>

### Step 242: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 243: `Holder: drop bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bag.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bag.

<<27>>
```

</details>

### Step 244: `Taker: pick bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's not closed.

<<27>>
```

</details>

### Step 245: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 246: `Taker: pick desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<27>>
```

</details>

### Step 247: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 248: `Taker: pick torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no torch here.

<<27>>
```

</details>

### Step 249: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 250: `Harnessimp: load obj 3131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the safe!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the safe!

<<27>>
```

</details>

### Step 251: `Harnessimp: set obj safe v1 13`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 252: `Taker: pick safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker picks the lock on the safe.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker picks the lock on the safe.

<<25>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You pick the lock on the safe.

<<27>>
```

</details>

### Step 253: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 254: `Taker: pick safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already unlocked.

<<27>>
```

</details>

### Step 255: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 256: `Taker: open safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker opens the safe.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker opens the safe.

<<25>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You open the safe.

<<27>>
```

</details>

### Step 257: `Taker: look in safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
The safe holds:
     Nothing.

<<27>>
```

</details>

### Step 258: `Harnessimp: set obj safe v2 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Taker: close safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker closes the safe.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker closes the safe.

<<25>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You close the safe.

<<27>>
```

</details>

### Step 260: `Taker: pick safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
It can't be unlocked.

<<27>>
```

</details>

### Step 261: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 262: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<27>>
```

</details>

### Step 263: `Harnessimp: set char cityguard level 40`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 264: `Taker: pick safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
The cityguard is standing too close to the lock.

<<27>>
```

</details>

### Step 265: `Taker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 266: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the cityguard.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the cityguard.

<<27>>
```

</details>

### Step 267: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 316, port 316.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 268: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 25/121  Mana: 102/118  Move: 115/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1443  Exp: 10000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 12  Carry weight: 56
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

### Step 269: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (10 lines).

<details><summary>output</summary>

```text
You are carrying:
( 2) a bread
     a key
     a girdle of many pouches
     a leather pouch
     a box
     a torch
     a battle axe

<<25>>
```

</details>

### Step 270: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<25>>
```

</details>

### Step 271: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

Holder drops a bread.
Holder drops a key.
Holder drops a girdle of many pouches.
Holder drops a leather pouch.
Holder drops a bread.
Holder drops a box.
Holder drops a torch.
Holder drops a battle axe.

<<20>>
```

</details>

#### Holder

Same on both (10 lines).

<details><summary>output</summary>

```text
You drop a bread.
You drop a key.
You drop a girdle of many pouches.
You drop a leather pouch.
You drop a bread.
You drop a box.
You drop a torch.
You drop a battle axe.

<<25>>
```

</details>

#### Taker

Same on both (11 lines).

<details><summary>output</summary>

```text

Holder drops a bread.
Holder drops a key.
Holder drops a girdle of many pouches.
Holder drops a leather pouch.
Holder drops a bread.
Holder drops a box.
Holder drops a torch.
Holder drops a battle axe.

<<27>>
```

</details>

### Step 272: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<27>>
```

</details>

### Step 273: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<27>>
```

</details>

### Step 274: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<25>>
```

</details>

### Step 275: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 276: `Harnessimp: rngseed 152004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 277: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<27>>
```

</details>

### Step 278: `Harnessimp: give cap Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Holder.

<<27>>
```

</details>

### Step 279: `Harnessimp: load obj 3063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather boots!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather boots!

<<27>>
```

</details>

### Step 280: `Harnessimp: give boots Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a pair of leather boots to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a pair of leather boots.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a pair of leather boots to Holder.

<<27>>
```

</details>

### Step 281: `Harnessimp: load obj 3064`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather gloves!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather gloves!

<<27>>
```

</details>

### Step 282: `Harnessimp: give gloves Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a pair of leather gloves to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a pair of leather gloves.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a pair of leather gloves to Holder.

<<27>>
```

</details>

### Step 283: `Harnessimp: load obj 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather sleeves!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather sleeves!

<<27>>
```

</details>

### Step 284: `Harnessimp: give sleeves Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a pair of leather sleeves to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a pair of leather sleeves.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a pair of leather sleeves to Holder.

<<27>>
```

</details>

### Step 285: `Harnessimp: load obj 3062`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather pants!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of leather pants!

<<27>>
```

</details>

### Step 286: `Harnessimp: give pants Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a pair of leather pants to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a pair of leather pants.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a pair of leather pants to Holder.

<<27>>
```

</details>

### Step 287: `Harnessimp: load obj 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather jerkin!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather jerkin!

<<27>>
```

</details>

### Step 288: `Harnessimp: give jerkin Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather jerkin to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather jerkin.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather jerkin to Holder.

<<27>>
```

</details>

### Step 289: `Harnessimp: load obj 3053`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather belt!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather belt!

<<27>>
```

</details>

### Step 290: `Harnessimp: give belt Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather belt to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather belt.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather belt to Holder.

<<27>>
```

</details>

### Step 291: `Harnessimp: load obj 3052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<27>>
```

</details>

### Step 292: `Harnessimp: give bracer Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather bracer to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather bracer.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather bracer to Holder.

<<27>>
```

</details>

### Step 293: `Harnessimp: load obj 3052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<27>>
```

</details>

### Step 294: `Harnessimp: give bracer Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather bracer to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather bracer.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather bracer to Holder.

<<27>>
```

</details>

### Step 295: `Harnessimp: load obj 3052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<27>>
```

</details>

### Step 296: `Harnessimp: give bracer Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather bracer to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather bracer.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather bracer to Holder.

<<27>>
```

</details>

### Step 297: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<27>>
```

</details>

### Step 298: `Harnessimp: give ring Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a ring of protection to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a ring of protection.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a ring of protection to Holder.

<<27>>
```

</details>

### Step 299: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<27>>
```

</details>

### Step 300: `Harnessimp: give ring Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a ring of protection to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a ring of protection.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a ring of protection to Holder.

<<27>>
```

</details>

### Step 301: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<27>>
```

</details>

### Step 302: `Harnessimp: give ring Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a ring of protection to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a ring of protection.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a ring of protection to Holder.

<<27>>
```

</details>

### Step 303: `Harnessimp: load obj 1509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bead necklace!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bead necklace!

<<27>>
```

</details>

### Step 304: `Harnessimp: give necklace Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bead necklace to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bead necklace.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bead necklace to Holder.

<<27>>
```

</details>

### Step 305: `Harnessimp: load obj 1509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bead necklace!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bead necklace!

<<27>>
```

</details>

### Step 306: `Harnessimp: give necklace Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bead necklace to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bead necklace.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bead necklace to Holder.

<<27>>
```

</details>

### Step 307: `Harnessimp: load obj 1509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bead necklace!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bead necklace!

<<27>>
```

</details>

### Step 308: `Harnessimp: give necklace Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bead necklace to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bead necklace.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bead necklace to Holder.

<<27>>
```

</details>

### Step 309: `Harnessimp: load obj 3361`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a standard issue cape!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a standard issue cape!

<<27>>
```

</details>

### Step 310: `Harnessimp: give cape Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a standard issue cape to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a standard issue cape.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a standard issue cape to Holder.

<<27>>
```

</details>

### Step 311: `Harnessimp: load obj 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<27>>
```

</details>

### Step 312: `Harnessimp: give wand Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a wand of magic missiles to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a wand of magic missiles.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Holder.

<<27>>
```

</details>

### Step 313: `Harnessimp: load obj 3026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a battle axe!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a battle axe!

<<27>>
```

</details>

### Step 314: `Harnessimp: give axe Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a battle axe to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a battle axe.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a battle axe to Holder.

<<27>>
```

</details>

### Step 315: `Harnessimp: load obj 3124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<27>>
```

</details>

### Step 316: `Harnessimp: give long Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a long sword to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a long sword.

<<25>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a long sword to Holder.

<<27>>
```

</details>

### Step 317: `Holder: remove all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<25>>
```

</details>

### Step 318: `Holder: wear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Wear, wield, or hold what?

<<25>>
```

</details>

### Step 319: `Holder: wear nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<25>>
```

</details>

### Step 320: `Holder: remove`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Remove what?

<<30>>
```

</details>

### Step 321: `Holder: remove nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<30>>
```

</details>

### Step 322: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<30>>
```

</details>

### Step 323: `Holder: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.
Holder holds a wand of magic missiles in his hand.
Holder wears a standard issue cape about his torso.
Holder wears a bead necklace around his neck.
Holder wears a bead necklace around his neck.
Holder wears a ring of protection on his left finger.
Holder wears a ring of protection on his right finger.
Holder wears a leather bracer around his left wrist.
Holder wears a leather bracer around his right wrist.
Holder wears a leather belt about his waist.
Holder wears a pair of leather pants on his legs.
Holder wears a pair of leather sleeves on his arms.
Holder wears a pair of leather gloves on his hands.
Holder wears a pair of leather boots on his feet.
Holder wears a leather cap on his head.

<<20>>
```

</details>

#### Holder

Same on both (17 lines).

<details><summary>output</summary>

```text
You must be level 26 to use this object.
You hold a wand of magic missiles in your hand.
You wear a standard issue cape about your torso.
You wear a bead necklace around your neck.
You wear a bead necklace around your neck.
You wear a ring of protection on your left finger.
You wear a ring of protection on your right finger.
You wear a leather bracer around your left wrist.
You wear a leather bracer around your right wrist.
You wear a leather belt about your waist.
You wear a pair of leather pants on your legs.
You wear a pair of leather sleeves on your arms.
You wear a pair of leather gloves on your hands.
You wear a pair of leather boots on your feet.
You wear a leather cap on your head.

<<30>>
```

</details>

#### Taker

Same on both (18 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.
Holder holds a wand of magic missiles in his hand.
Holder wears a standard issue cape about his torso.
Holder wears a bead necklace around his neck.
Holder wears a bead necklace around his neck.
Holder wears a ring of protection on his left finger.
Holder wears a ring of protection on his right finger.
Holder wears a leather bracer around his left wrist.
Holder wears a leather bracer around his right wrist.
Holder wears a leather belt about his waist.
Holder wears a pair of leather pants on his legs.
Holder wears a pair of leather sleeves on his arms.
Holder wears a pair of leather gloves on his hands.
Holder wears a pair of leather boots on his feet.
Holder wears a leather cap on his head.

<<34>>
```

</details>

### Step 324: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (21 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on head>      a leather cap
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather belt
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<wielded>           a sub issue sword
<held>              a wand of magic missiles

<<30>>
```

</details>

### Step 325: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (9 lines).

<details><summary>output</summary>

```text
You are carrying:
     a long sword
     a battle axe
     a bead necklace
     a ring of protection
     a leather bracer
     a leather jerkin

<<30>>
```

</details>

### Step 326: `Holder: wear ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a ring of protection.
Holder wears a ring of protection on his left finger.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You stop using a ring of protection.
You wear a ring of protection on your left finger.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a ring of protection.
Holder wears a ring of protection on his left finger.

<<34>>
```

</details>

### Step 327: `Holder: wear necklace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a bead necklace.
Holder wears a bead necklace around his neck.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You stop using a bead necklace.
You wear a bead necklace around your neck.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a bead necklace.
Holder wears a bead necklace around his neck.

<<34>>
```

</details>

### Step 328: `Holder: wear bracer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a leather bracer.
Holder wears a leather bracer around his left wrist.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You stop using a leather bracer.
You wear a leather bracer around your left wrist.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a leather bracer.
Holder wears a leather bracer around his left wrist.

<<34>>
```

</details>

### Step 329: `Holder: wield axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a sub issue sword.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You stop using a sub issue sword.
You need two hands free for that weapon.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a sub issue sword.

<<34>>
```

</details>

### Step 330: `Holder: remove shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a sub issue shield.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue shield.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a sub issue shield.

<<34>>
```

</details>

### Step 331: `Holder: wield axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wields a battle axe.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You wield a battle axe.
You don't even know which end is up on a battle axe.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wields a battle axe.

<<34>>
```

</details>

### Step 332: `Holder: wear shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Your hands are tied up with your weapon!

<<30>>
```

</details>

### Step 333: `Holder: hold wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<30>>
```

</details>

### Step 334: `Holder: wear long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You must be level 26 to use this object.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.

<<34>>
```

</details>

### Step 335: `Holder: wield long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You must be level 26 to use this object.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.

<<34>>
```

</details>

### Step 336: `Holder: remove cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a standard issue cape.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a standard issue cape.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a standard issue cape.

<<34>>
```

</details>

### Step 337: `Holder: remove cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a leather cap.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a leather cap.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a leather cap.

<<34>>
```

</details>

### Step 338: `Holder: wear cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wears a standard issue cape about his torso.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You wear a standard issue cape about your torso.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wears a standard issue cape about his torso.

<<34>>
```

</details>

### Step 339: `Holder: remove axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a battle axe.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a battle axe.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a battle axe.

<<34>>
```

</details>

### Step 340: `Holder: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You must be level 26 to use this object.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder tries to use a long sword, but is too inexperienced.

<<34>>
```

</details>

### Step 341: `Holder: wear shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wears a sub issue shield as a shield.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You wear a sub issue shield as a shield.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wears a sub issue shield as a shield.

<<34>>
```

</details>

### Step 342: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather belt
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<held>              a wand of magic missiles

<<30>>
```

</details>

### Step 343: `Harnessimp: load obj 3025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a hand axe!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a hand axe!

<<34>>
```

</details>

### Step 344: `Harnessimp: set obj hand weight 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 345: `Harnessimp: give hand Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a hand axe to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a hand axe.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a hand axe to Holder.

<<34>>
```

</details>

### Step 346: `Holder: wield hand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It is too heavy for you to wield.

<<30>>
```

</details>

### Step 347: `Harnessimp: load obj 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather girdle!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather girdle!

<<34>>
```

</details>

### Step 348: `Harnessimp: set obj girdle extra 4096`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 349: `Harnessimp: give girdle Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather girdle to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather girdle.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather girdle to Holder.

<<34>>
```

</details>

### Step 350: `Holder: wear girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder stops using a leather belt.
Holder wears a leather girdle about his waist.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You stop using a leather belt.
You wear a leather girdle about your waist.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a leather belt.
Holder wears a leather girdle about his waist.

<<34>>
```

</details>

### Step 351: `Holder: remove girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't remove a leather girdle.

<<30>>
```

</details>

### Step 352: `Harnessimp: load obj 3067`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a hard leather cap!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a hard leather cap!

<<34>>
```

</details>

### Step 353: `Harnessimp: set obj cap extra 2048`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 354: `Harnessimp: give cap Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a hard leather cap to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a hard leather cap.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a hard leather cap to Holder.

<<34>>
```

</details>

### Step 355: `Holder: wear cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder wears a hard leather cap on his head.
Holder is zapped by a hard leather cap and drops it.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You wear a hard leather cap on your head.
You are zapped by a hard leather cap and drop it.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder wears a hard leather cap on his head.
Holder is zapped by a hard leather cap and drops it.

<<34>>
```

</details>

### Step 356: `Holder: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A hard leather cap is lying on the ground.
Taker the Master of Touch is here.
Harnessimp the Swordpupil is here.

<<30>>
```

</details>

### Step 357: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 131, port 131.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 358: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30/121  Mana: 104/118  Move: 130/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1443  Exp: 10000
Armor: pierce: 79  bash: 66  slash: 68  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 23  Carry weight: 148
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

### Step 359: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (13 lines).

<details><summary>output</summary>

```text
You are carrying:
     a hand axe
     a long sword
     a battle axe
     a bead necklace
     a ring of protection
     a leather bracer
     a leather belt
     a leather jerkin
     a leather cap
     a sub issue sword

<<30>>
```

</details>

### Step 360: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<held>              a wand of magic missiles

<<30>>
```

</details>

### Step 361: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text

Holder drops a hand axe.
Holder drops a long sword.
Holder drops a battle axe.
Holder drops a bead necklace.
Holder drops a ring of protection.
Holder drops a leather bracer.
Holder drops a leather belt.
Holder drops a leather jerkin.
Holder drops a leather cap.
Holder drops a sub issue sword.
A sub issue sword dissolves into smoke.

<<20>>
```

</details>

#### Holder

Same on both (13 lines).

<details><summary>output</summary>

```text
You drop a hand axe.
You drop a long sword.
You drop a battle axe.
You drop a bead necklace.
You drop a ring of protection.
You drop a leather bracer.
You drop a leather belt.
You drop a leather jerkin.
You drop a leather cap.
You drop a sub issue sword.
A sub issue sword dissolves into smoke.

<<30>>
```

</details>

#### Taker

Same on both (14 lines).

<details><summary>output</summary>

```text

Holder drops a hand axe.
Holder drops a long sword.
Holder drops a battle axe.
Holder drops a bead necklace.
Holder drops a ring of protection.
Holder drops a leather bracer.
Holder drops a leather belt.
Holder drops a leather jerkin.
Holder drops a leather cap.
Holder drops a sub issue sword.
A sub issue sword dissolves into smoke.

<<34>>
```

</details>

### Step 362: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<34>>
```

</details>

### Step 363: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 364: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 365: `Harnessimp: rngseed 152005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 366: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 367: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 368: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 369: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 370: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 371: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 372: `Harnessimp: load obj 7704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small demon's amulet!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small demon's amulet!

<<34>>
```

</details>

### Step 373: `Harnessimp: give amulet Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small demon's amulet to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small demon's amulet.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small demon's amulet to Holder.

<<34>>
```

</details>

### Step 374: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<34>>
```

</details>

### Step 375: `Holder: give`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Give what to whom?

<<30>>
```

</details>

### Step 376: `Holder: give bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Give what to whom?

<<30>>
```

</details>

### Step 377: `Holder: give bread nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<30>>
```

</details>

### Step 378: `Holder: give nothing Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<30>>
```

</details>

### Step 379: `Holder: give bread Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives a bread to Taker.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Taker.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives you a bread.

<<34>>
```

</details>

### Step 380: `Holder: give amulet Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't let go of it.

<<30>>
```

</details>

### Step 381: `Holder: give bread self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives a bread to Holder.

<<34>>
```

</details>

### Step 382: `Holder: give bread beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives a bread to the beggar.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to the beggar.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gives a bread to the beggar.

<<34>>
```

</details>

### Step 383: `Holder: give all Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<30>>
```

</details>

### Step 384: `Harnessimp: set skill Harnessimp all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 385: `Harnessimp: set char Harnessimp mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 386: `Harnessimp: restore Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 387: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<34>>
```

</details>

### Step 388: `Harnessimp: cast invisibility box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A box fades out of sight.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'invisibility'.
Something fades out of sight.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'uizuguburuhl'.
Something fades out of sight.

<<34>>
```

</details>

### Step 389: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 390: `Harnessimp: give box Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker can't see it.

<<20>>
```

</details>

### Step 391: `Harnessimp: drop box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a box.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops something.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops something.

<<34>>
```

</details>

### Step 392: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 76, port 76.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 393: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30/121  Mana: 104/118  Move: 130/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1443  Exp: 10000
Armor: pierce: 79  bash: 66  slash: 68  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 16  Carry weight: 70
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

### Step 394: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
     a small demon's amulet
     a bread

<<30>>
```

</details>

### Step 395: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<held>              a wand of magic missiles

<<30>>
```

</details>

### Step 396: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 34/281  Mana: 106/158  Move: 160/274  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 8  Silver: 14  Exp: 30000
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

### Step 397: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bread

<<34>>
```

</details>

### Step 398: `Taker: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue dagger

<<34>>
```

</details>

### Step 399: `Harnessimp: stat mob beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 21/21  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 1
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

### Step 400: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bread.

<<34>>
```

</details>

### Step 401: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker drops a bread.

<<30>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<34>>
```

</details>

### Step 402: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<34>>
```

</details>

### Step 403: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 404: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 405: `Harnessimp: rngseed 152006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 406: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 407: `Harnessimp: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<34>>
```

</details>

### Step 408: `Harnessimp: load obj 3135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<34>>
```

</details>

### Step 409: `Harnessimp: load obj 3030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<34>>
```

</details>

### Step 410: `Harnessimp: drop torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a torch.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a torch.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a torch.

<<34>>
```

</details>

### Step 411: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<34>>
```

</details>

### Step 412: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a ring of protection.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ring of protection.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a ring of protection.

<<34>>
```

</details>

### Step 413: `Harnessimp: load obj 3349`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a glowing long sword!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a glowing long sword!

<<34>>
```

</details>

### Step 414: `Harnessimp: drop long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a glowing long sword.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a glowing long sword.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a glowing long sword.

<<34>>
```

</details>

### Step 415: `Holder: sacrifice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder offers himself to Mota, who graciously declines.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Mota appreciates your offer and may accept it later.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder offers himself to Mota, who graciously declines.

<<34>>
```

</details>

### Step 416: `Holder: sacrifice Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder offers himself to Mota, who graciously declines.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Mota appreciates your offer and may accept it later.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder offers himself to Mota, who graciously declines.

<<34>>
```

</details>

### Step 417: `Holder: sacrifice nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find it.

<<30>>
```

</details>

### Step 418: `Holder: sacrifice fountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
A fountain is not an acceptable sacrifice.

<<30>>
```

</details>

### Step 419: `Holder: sacrifice bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder sacrifices a bread to Mota.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Mota gives you one silver coin for your sacrifice.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder sacrifices a bread to Mota.

<<34>>
```

</details>

### Step 420: `Holder: junk torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder sacrifices a torch to Mota.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Mota gives you one silver coin for your sacrifice.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder sacrifices a torch to Mota.

<<34>>
```

</details>

### Step 421: `Holder: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 88 gold, 1445 silver, and 10000 experience (1000 exp to level).

<<30>>
```

</details>

### Step 422: `Taker: follow Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker now follows you.

<<30>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Holder.

<<34>>
```

</details>

### Step 423: `Holder: group Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker joins Holder's group.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker joins your group.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Holder's group.

<<34>>
```

</details>

### Step 424: `Holder: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<30>>
```

</details>

### Step 425: `Holder: tap ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder sacrifices a ring of protection to Mota.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
Mota gives you 24 silver coins for your sacrifice.
You split 24 silver coins. Your share is 12 silver.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder splits 24 silver coins. Your share is 12 silver.
Holder sacrifices a ring of protection to Mota.

<<34>>
```

</details>

### Step 426: `Holder: sacrifice long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder sacrifices a glowing long sword to Mota.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
Mota gives you 87 silver coins for your sacrifice.
You split 87 silver coins. Your share is 44 silver.

<<30>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder splits 87 silver coins. Your share is 43 silver.
Holder sacrifices a glowing long sword to Mota.

<<34>>
```

</details>

### Step 427: `Holder: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 88 gold, 1501 silver, and 10000 experience (1000 exp to level).

<<30>>
```

</details>

### Step 428: `Taker: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 8 gold, 69 silver, and 30000 experience (1000 exp to level).

<<34>>
```

</details>

### Step 429: `Holder: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<30>>
```

</details>

### Step 430: `Taker: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker stops following you.

<<30>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Holder.

<<34>>
```

</details>

### Step 431: `Harnessimp: rngstat`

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

### Step 432: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 30/121  Mana: 104/118  Move: 130/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1501  Exp: 10000
Armor: pierce: 79  bash: 66  slash: 68  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 15  Carry weight: 70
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

### Step 433: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a small demon's amulet

<<30>>
```

</details>

### Step 434: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<held>              a wand of magic missiles

<<30>>
```

</details>

### Step 435: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 34/281  Mana: 106/158  Move: 160/274  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 8  Silver: 69  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 436: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     Nothing.

<<34>>
```

</details>

### Step 437: `Taker: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue dagger

<<34>>
```

</details>

### Step 438: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<30>>
```

</details>

### Step 439: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<34>>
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

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<34>>
```

</details>

### Step 441: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 442: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 443: `Harnessimp: rngseed 152007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 444: `Harnessimp: set char Holder full 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 445: `Harnessimp: set char Holder thirst 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 446: `Harnessimp: set char Holder hunger 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 447: `Harnessimp: set char Holder drunk 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 448: `Harnessimp: load obj 3135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<34>>
```

</details>

### Step 449: `Harnessimp: load obj 3138`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a buffalo water skin!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a buffalo water skin!

<<34>>
```

</details>

### Step 450: `Harnessimp: give skin Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a buffalo water skin to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a buffalo water skin.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a buffalo water skin to Holder.

<<34>>
```

</details>

### Step 451: `Harnessimp: load obj 3602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a brandy bottle!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a brandy bottle!

<<34>>
```

</details>

### Step 452: `Harnessimp: give brandy Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a brandy bottle to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a brandy bottle.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a brandy bottle to Holder.

<<34>>
```

</details>

### Step 453: `Harnessimp: load obj 3100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a cup of tea!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a cup of tea!

<<34>>
```

</details>

### Step 454: `Harnessimp: give tea Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a cup of tea to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a cup of tea.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a cup of tea to Holder.

<<34>>
```

</details>

### Step 455: `Harnessimp: load obj 3003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bottle of firebreather!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bottle of firebreather!

<<34>>
```

</details>

### Step 456: `Harnessimp: give firebreather Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bottle of firebreather to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bottle of firebreather.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bottle of firebreather to Holder.

<<34>>
```

</details>

### Step 457: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 458: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 459: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 460: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 461: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 462: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 463: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 464: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 465: `Harnessimp: load obj 9225`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created magic dust!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created magic dust!

<<34>>
```

</details>

### Step 466: `Harnessimp: give dust Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give magic dust to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you magic dust.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives magic dust to Holder.

<<34>>
```

</details>

### Step 467: `Harnessimp: load obj 7723`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a tasty-looking chocolate mint!

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a tasty-looking chocolate mint!

<<34>>
```

</details>

### Step 468: `Harnessimp: give mint Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a tasty-looking chocolate mint to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a tasty-looking chocolate mint.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a tasty-looking chocolate mint to Holder.

<<34>>
```

</details>

### Step 469: `Holder: eat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Eat what?

<<30>>
```

</details>

### Step 470: `Holder: eat nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<30>>
```

</details>

### Step 471: `Holder: eat skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
That's not edible.

<<30>>
```

</details>

### Step 472: `Holder: eat bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder eats a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You eat a bread.
You are no longer hungry.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder eats a bread.

<<34>>
```

</details>

### Step 473: `Holder: eat dust`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder eats magic dust.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You eat magic dust.
Your eyes tingle.

<<30>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder eats magic dust.

<<34>>
```

</details>

### Step 474: `Holder: eat mint`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder eats a tasty-looking chocolate mint.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You eat a tasty-looking chocolate mint.
You feel fully refreshed!
A warm feeling fills your body.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder eats a tasty-looking chocolate mint.

<<34>>
```

</details>

### Step 475: `Harnessimp: set char Holder full 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 476: `Holder: eat bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder eats a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You eat a bread.
You are full.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder eats a bread.

<<34>>
```

</details>

### Step 477: `Holder: eat bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are too full to eat more.

<<121>>
```

</details>

### Step 478: `Holder: eat bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are too full to eat more.

<<121>>
```

</details>

### Step 479: `Harnessimp: set char Holder full 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 480: `Holder: drink`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder drinks water from a fountain.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drink water from a fountain.
Your thirst is quenched.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks water from a fountain.

<<34>>
```

</details>

### Step 481: `Holder: drink fountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks water from a fountain.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drink water from a fountain.
Your thirst is quenched.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks water from a fountain.

<<34>>
```

</details>

### Step 482: `Holder: drink skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks water from a buffalo water skin.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drink water from a buffalo water skin.
Your thirst is quenched.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks water from a buffalo water skin.

<<34>>
```

</details>

### Step 483: `Holder: drink brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It is already empty.

<<121>>
```

</details>

### Step 484: `Holder: drink tea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks tea from a cup of tea.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drink tea from a cup of tea.
Your thirst is quenched.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks tea from a cup of tea.

<<34>>
```

</details>

### Step 485: `Holder: drink nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find it.

<<121>>
```

</details>

### Step 486: `Holder: drink bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't drink from that.

<<121>>
```

</details>

### Step 487: `Holder: drink firebreather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks firebreather from a bottle of firebreather.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drink firebreather from a bottle of firebreather.
Your thirst is quenched.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks firebreather from a bottle of firebreather.

<<34>>
```

</details>

### Step 488: `Holder: drink firebreather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks firebreather from a bottle of firebreather.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You drink firebreather from a bottle of firebreather.
You feel drunk.
Your thirst is quenched.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks firebreather from a bottle of firebreather.

<<34>>
```

</details>

### Step 489: `Holder: drink firebreather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You fail to reach your mouth.  *Hic*

<<121>>
```

</details>

### Step 490: `Harnessimp: set char Holder drunk 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 491: `Harnessimp: set char Holder full 46`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 492: `Holder: drink skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You're too full to drink more.

<<121>>
```

</details>

### Step 493: `Harnessimp: set char Holder full 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 494: `Harnessimp: set char Holder thirst 47`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 495: `Holder: drink skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder drinks water from a buffalo water skin.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drink water from a buffalo water skin.
Your thirst is quenched.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drinks water from a buffalo water skin.

<<34>>
```

</details>

### Step 496: `Harnessimp: set char Holder thirst 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 497: `Holder: fill`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Fill what?

<<121>>
```

</details>

### Step 498: `Holder: fill nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<121>>
```

</details>

### Step 499: `Holder: fill bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fill that.

<<121>>
```

</details>

### Step 500: `Holder: fill skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder fills a buffalo water skin with water from a fountain.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You fill a buffalo water skin with water from a fountain.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder fills a buffalo water skin with water from a fountain.

<<34>>
```

</details>

### Step 501: `Holder: fill skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Your container is full.

<<121>>
```

</details>

### Step 502: `Holder: fill tea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder fills a cup of tea with water from a fountain.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You fill a cup of tea with water from a fountain.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder fills a cup of tea with water from a fountain.

<<34>>
```

</details>

### Step 503: `Holder: pour`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Pour what into what?

<<121>>
```

</details>

### Step 504: `Holder: pour nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Pour what into what?

<<121>>
```

</details>

### Step 505: `Holder: pour bread out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
That's not a drink container.

<<121>>
```

</details>

### Step 506: `Holder: pour tea out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder inverts a cup of tea, spilling water all over the ground.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You invert a cup of tea, spilling water all over the ground.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder inverts a cup of tea, spilling water all over the ground.

<<34>>
```

</details>

### Step 507: `Holder: pour tea out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already empty.

<<121>>
```

</details>

### Step 508: `Holder: fill tea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder fills a cup of tea with water from a fountain.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You fill a cup of tea with water from a fountain.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder fills a cup of tea with water from a fountain.

<<34>>
```

</details>

### Step 509: `Holder: pour skin brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder pours water from a buffalo water skin into a brandy bottle.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You pour water from a buffalo water skin into a brandy bottle.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder pours water from a buffalo water skin into a brandy bottle.

<<34>>
```

</details>

### Step 510: `Holder: pour brandy skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder pours water from a brandy bottle into a buffalo water skin.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You pour water from a brandy bottle into a buffalo water skin.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder pours water from a brandy bottle into a buffalo water skin.

<<34>>
```

</details>

### Step 511: `Holder: pour skin skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You cannot change the laws of physics!

<<121>>
```

</details>

### Step 512: `Holder: pour skin Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text
They aren't holding anything.
<<121>>
```

</details>

### Step 513: `Holder: drink brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
It is already empty.

<<121>>
```

</details>

### Step 514: `Harnessimp: load obj 3102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a cup of water!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a cup of water!

<<34>>
```

</details>

### Step 515: `Harnessimp: set obj cup wear 16385`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 516: `Harnessimp: give cup Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a cup of water to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a cup of water to Taker.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a cup of water.

<<34>>
```

</details>

### Step 517: `Taker: hold cup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker holds a cup of water in his hand.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker holds a cup of water in his hand.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a cup of water in your hand.

<<34>>
```

</details>

### Step 518: `Holder: pour skin Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
A cup of water is already filled to the top.

<<121>>
```

</details>

### Step 519: `Taker: remove cup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker stops using a cup of water.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker stops using a cup of water.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a cup of water.

<<34>>
```

</details>

### Step 520: `Taker: drop cup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker drops a cup of water.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker drops a cup of water.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cup of water.

<<34>>
```

</details>

### Step 521: `Harnessimp: load obj 3100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a cup of tea!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a cup of tea!

<<34>>
```

</details>

### Step 522: `Harnessimp: set obj tea wear 16385`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 523: `Harnessimp: give tea Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a cup of tea to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a cup of tea to Taker.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a cup of tea.

<<34>>
```

</details>

### Step 524: `Taker: hold tea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker holds a cup of tea in his hand.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker holds a cup of tea in his hand.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a cup of tea in your hand.

<<34>>
```

</details>

### Step 525: `Holder: pour skin Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
They don't hold the same liquid.

<<121>>
```

</details>

### Step 526: `Taker: drink tea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker drinks tea from a cup of tea.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker drinks tea from a cup of tea.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text
You drink tea from a cup of tea.
You are full.
Your thirst is quenched.

<<34>>
```

</details>

### Step 527: `Taker: remove tea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker stops using a cup of tea.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker stops using a cup of tea.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a cup of tea.

<<34>>
```

</details>

### Step 528: `Harnessimp: load obj 3602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a brandy bottle!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a brandy bottle!

<<34>>
```

</details>

### Step 529: `Harnessimp: set obj brandy wear 16385`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 530: `Harnessimp: give brandy Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a brandy bottle to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a brandy bottle to Taker.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a brandy bottle.

<<34>>
```

</details>

### Step 531: `Taker: hold brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker holds a brandy bottle in his hand.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker holds a brandy bottle in his hand.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a brandy bottle in your hand.

<<34>>
```

</details>

### Step 532: `Holder: pour skin Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder pours some water for Taker.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You pour some water for Taker.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder pours you some water.

<<34>>
```

</details>

### Step 533: `Taker: drink brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker drinks water from a brandy bottle.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker drinks water from a brandy bottle.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text
You drink water from a brandy bottle.
You are full.
Your thirst is quenched.

<<34>>
```

</details>

### Step 534: `Harnessimp: set char Holder full 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 535: `Harnessimp: set char Holder thirst 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 536: `Harnessimp: set char Holder drunk 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 537: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<34>>
```

</details>

### Step 538: `Harnessimp: set obj bread v3 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 539: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<34>>
```

</details>

### Step 540: `Holder: eat bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder eats a bread.
Holder chokes and gags.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You eat a bread.
You choke and gag.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder eats a bread.
Holder chokes and gags.

<<34>>
```

</details>

### Step 541: `Harnessimp: load obj 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bottle of beer!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bottle of beer!

<<34>>
```

</details>

### Step 542: `Harnessimp: set obj bottle v3 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 543: `Harnessimp: give bottle Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bottle of beer to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bottle of beer.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bottle of beer to Holder.

<<34>>
```

</details>

### Step 544: `Holder: drink bottle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder drinks beer from a bottle of beer.
Holder chokes and gags.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drink beer from a bottle of beer.
You choke and gag.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder drinks beer from a bottle of beer.
Holder chokes and gags.

<<34>>
```

</details>

### Step 545: `Holder: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: poison
Spell: detect invis

<<121>>
```

</details>

### Step 546: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 121/121  Mana: 104/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1501  Exp: 10000
Armor: pierce: 79  bash: 66  slash: 68  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 9  Hunger: 42  Full: 21  Drunk: 4
Carry number: 22  Carry weight: 81
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis poison
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'poison' modifies none by 0 for 72 hours with bits poison, level 15.
Spell: 'detect invis' modifies none by 0 for 20 hours with bits detect_invis, level 20.

<<20>>
```

</details>

### Step 547: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 144, port 144.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 548: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 121/121  Mana: 104/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1501  Exp: 10000
Armor: pierce: 79  bash: 66  slash: 68  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 9  Hunger: 42  Full: 21  Drunk: 4
Carry number: 22  Carry weight: 81
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis poison
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'poison' modifies none by 0 for 72 hours with bits poison, level 15.
Spell: 'detect invis' modifies none by 0 for 20 hours with bits detect_invis, level 20.
Holder shivers and suffers.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

You shiver and suffer.

<<119>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder shivers and suffers.

<<41>>
```

</details>

### Step 549: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (10 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bottle of beer
( 2) a bread
     a bottle of firebreather
     a cup of tea
     a brandy bottle
     a buffalo water skin
     a small demon's amulet

<<119>>
```

</details>

### Step 550: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<held>              a wand of magic missiles

<<119>>
```

</details>

### Step 551: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 41/281  Mana: 109/158  Move: 190/274  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 8  Silver: 69  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 45  Full: 46  Drunk: 0
Carry number: 6  Carry weight: 14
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

### Step 552: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a cup of tea

<<41>>
```

</details>

### Step 553: `Taker: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (8 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue dagger
<held>              a brandy bottle

<<41>>
```

</details>

### Step 554: `Harnessimp: restore Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<121>>
```

</details>

### Step 555: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Holder drops a bottle of beer.
Holder drops a bread.
Holder drops a bread.
Holder drops a bottle of firebreather.
Holder drops a cup of tea.
Holder drops a brandy bottle.
Holder drops a buffalo water skin.

<<20>>
```

</details>

#### Holder

Same on both (9 lines).

<details><summary>output</summary>

```text
You drop a bottle of beer.
You drop a bread.
You drop a bread.
You drop a bottle of firebreather.
You drop a cup of tea.
You drop a brandy bottle.
You drop a buffalo water skin.

<<121>>
```

</details>

#### Taker

Same on both (10 lines).

<details><summary>output</summary>

```text

Holder drops a bottle of beer.
Holder drops a bread.
Holder drops a bread.
Holder drops a bottle of firebreather.
Holder drops a cup of tea.
Holder drops a brandy bottle.
Holder drops a buffalo water skin.

<<41>>
```

</details>

### Step 556: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker drops a cup of tea.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker drops a cup of tea.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cup of tea.

<<41>>
```

</details>

### Step 557: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<41>>
```

</details>

### Step 558: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 559: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<41>>
```

</details>

### Step 560: `Harnessimp: rngseed 152008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 561: `Harnessimp: load obj 3083`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<41>>
```

</details>

### Step 562: `Harnessimp: give potion Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a potion of cure light wounds to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a potion of cure light wounds.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a potion of cure light wounds to Holder.

<<41>>
```

</details>

### Step 563: `Harnessimp: load obj 3082`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of divine protection!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of divine protection!

<<41>>
```

</details>

### Step 564: `Harnessimp: give divine Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a potion of divine protection to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a potion of divine protection.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a potion of divine protection to Holder.

<<41>>
```

</details>

### Step 565: `Harnessimp: load obj 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<41>>
```

</details>

### Step 566: `Harnessimp: give scroll Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a scroll of identify to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a scroll of identify.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Holder.

<<41>>
```

</details>

### Step 567: `Harnessimp: load obj 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<41>>
```

</details>

### Step 568: `Harnessimp: give scroll Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a scroll of identify to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a scroll of identify.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Holder.

<<41>>
```

</details>

### Step 569: `Harnessimp: load obj 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of identify!

<<41>>
```

</details>

### Step 570: `Harnessimp: give scroll Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a scroll of identify to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a scroll of identify.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of identify to Holder.

<<41>>
```

</details>

### Step 571: `Harnessimp: load obj 3042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of recall!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a scroll of recall!

<<41>>
```

</details>

### Step 572: `Harnessimp: give scroll Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a scroll of recall to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a scroll of recall.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a scroll of recall to Holder.

<<41>>
```

</details>

### Step 573: `Harnessimp: load obj 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<41>>
```

</details>

### Step 574: `Harnessimp: give wand Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a wand of magic missiles to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a wand of magic missiles.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Holder.

<<41>>
```

</details>

### Step 575: `Harnessimp: load obj 1373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<41>>
```

</details>

### Step 576: `Harnessimp: give figurine Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small figurine to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small figurine.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Holder.

<<41>>
```

</details>

### Step 577: `Harnessimp: load obj 3138`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a buffalo water skin!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a buffalo water skin!

<<41>>
```

</details>

### Step 578: `Harnessimp: give skin Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a buffalo water skin to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a buffalo water skin.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a buffalo water skin to Holder.

<<41>>
```

</details>

### Step 579: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<41>>
```

</details>

### Step 580: `Harnessimp: set char beggar hp 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 581: `Harnessimp: restore beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 582: `Holder: quaff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Quaff what?

<<121>>
```

</details>

### Step 583: `Holder: quaff nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that potion.

<<121>>
```

</details>

### Step 584: `Holder: quaff skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can quaff only potions.

<<121>>
```

</details>

### Step 585: `Holder: quaff divine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
This liquid is too powerful for you to drink.

<<121>>
```

</details>

### Step 586: `Holder: quaff light`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder quaffs a potion of cure light wounds.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You quaff a potion of cure light wounds.
You feel better!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder quaffs a potion of cure light wounds.

<<41>>
```

</details>

### Step 587: `Holder: recite`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that scroll.

<<121>>
```

</details>

### Step 588: `Holder: recite nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that scroll.

<<121>>
```

</details>

### Step 589: `Holder: recite skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can recite only scrolls.

<<121>>
```

</details>

### Step 590: `Holder: recite recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
This scroll is too complex for you to comprehend.

<<121>>
```

</details>

### Step 591: `Holder: recite identify`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder recites a scroll of identify.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You recite a scroll of identify.
You mispronounce a syllable.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder recites a scroll of identify.

<<41>>
```

</details>

### Step 592: `Holder: recite identify skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder recites a scroll of identify.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You recite a scroll of identify.
You mispronounce a syllable.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder recites a scroll of identify.

<<41>>
```

</details>

### Step 593: `Holder: zap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Zap whom or what?

<<121>>
```

</details>

### Step 594: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 595: `Holder: brandish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can brandish only with a staff.

<<121>>
```

</details>

### Step 596: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 597: `Holder: hold wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a wand of magic missiles.
Holder holds a wand of magic missiles in his hand.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You stop using a wand of magic missiles.
You hold a wand of magic missiles in your hand.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder stops using a wand of magic missiles.
Holder holds a wand of magic missiles in his hand.

<<41>>
```

</details>

### Step 598: `Holder: zap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Zap whom or what?

<<121>>
```

</details>

### Step 599: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 600: `Holder: zap nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find it.

<<121>>
```

</details>

### Step 601: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 602: `Holder: brandish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can brandish only with a staff.

<<121>>
```

</details>

### Step 603: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 604: `Holder: zap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder zaps the beggar with a wand of magic missiles.
Holder's efforts with a wand of magic missiles produce only smoke and sparks.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You zap the beggar with a wand of magic missiles.
Your efforts with a wand of magic missiles produce only smoke and sparks.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder zaps the beggar with a wand of magic missiles.
Holder's efforts with a wand of magic missiles produce only smoke and sparks.

<<41>>
```

</details>

### Step 605: `Holder: wait_out`

Passes: stock 25 (prompt), port 25 (prompt) (ran 25).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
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

### Step 607: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 608: `Harnessimp: set skill Holder scrolls 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 609: `Harnessimp: set skill Holder staves 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 610: `Harnessimp: set skill Holder wands 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 611: `Holder: recite identify`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder recites a scroll of identify.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You recite a scroll of identify.
You can't do that.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder recites a scroll of identify.

<<41>>
```

</details>

### Step 612: `Holder: recite identify skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that scroll.

<<121>>
```

</details>

### Step 613: `Holder: zap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder zaps the beggar with a wand of magic missiles.
Holder's magic missile hits the beggar.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You zap the beggar with a wand of magic missiles.
Your magic missile hits the beggar.
The beggar has a few scratches.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder zaps the beggar with a wand of magic missiles.
Holder's magic missile hits the beggar.

<<41>>
```

</details>

### Step 614: `Holder: wait_out`

Passes: stock 7 (prompt), port 7 (prompt) (ran 7).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Holder.
Holder scratches the beggar.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
You scratch the beggar.
The beggar has a few scratches.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Holder.
Holder scratches the beggar.

<<41>>
```

</details>

### Step 615: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 616: `Holder: wait_out`

Passes: stock 17 (prompt), port 17 (prompt) (ran 17).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 617: `Harnessimp: load obj 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a wand of magic missiles!

<<41>>
```

</details>

### Step 618: `Harnessimp: set obj wand v2 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 619: `Harnessimp: give wand Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a wand of magic missiles to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a wand of magic missiles.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a wand of magic missiles to Holder.

<<41>>
```

</details>

### Step 620: `Holder: remove wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder stops using a wand of magic missiles.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a wand of magic missiles.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a wand of magic missiles.

<<41>>
```

</details>

### Step 621: `Holder: hold wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder holds a wand of magic missiles in his hand.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a wand of magic missiles in your hand.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder holds a wand of magic missiles in his hand.

<<41>>
```

</details>

### Step 622: `Holder: zap beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Holder zaps the beggar with a wand of magic missiles.
Holder's magic missile hits the beggar.
Holder's a wand of magic missiles explodes into fragments.
The beggar's beating misses Holder.
Holder misses the beggar.

<<20>>
```

</details>

#### Holder

Same on both (8 lines).

<details><summary>output</summary>

```text
You zap the beggar with a wand of magic missiles.
Your magic missile hits the beggar.
Your a wand of magic missiles explodes into fragments.
The beggar's beating misses you.
You miss the beggar.
The beggar has a few scratches.

<<121>>
```

</details>

#### Taker

Same on both (8 lines).

<details><summary>output</summary>

```text

Holder zaps the beggar with a wand of magic missiles.
Holder's magic missile hits the beggar.
Holder's a wand of magic missiles explodes into fragments.
The beggar's beating misses Holder.
Holder misses the beggar.

<<41>>
```

</details>

### Step 623: `Holder: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder scratches the beggar.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
You scratch the beggar.
The beggar has a few scratches.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder scratches the beggar.

<<41>>
```

</details>

### Step 624: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 625: `Holder: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 626: `Holder: hold figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder holds a small figurine in his hand.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a small figurine in your hand.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder holds a small figurine in his hand.

<<41>>
```

</details>

### Step 627: `Holder: brandish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder brandishes a small figurine.
You feel better!

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
You brandish a small figurine.
Ok.
You feel better!
Ok.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder brandishes a small figurine.
You feel better!

<<60>>
```

</details>

### Step 628: `Holder: wait_out`

Passes: stock 25 (prompt), port 25 (prompt) (ran 25).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 629: `Harnessimp: load obj 1373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a small figurine!

<<60>>
```

</details>

### Step 630: `Harnessimp: set obj figurine v2 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 631: `Harnessimp: give figurine Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a small figurine to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a small figurine.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a small figurine to Holder.

<<60>>
```

</details>

### Step 632: `Holder: remove figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder stops using a small figurine.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a small figurine.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder stops using a small figurine.

<<60>>
```

</details>

### Step 633: `Holder: hold figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder holds a small figurine in his hand.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You hold a small figurine in your hand.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder holds a small figurine in his hand.

<<60>>
```

</details>

### Step 634: `Holder: brandish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder brandishes a small figurine.
You feel better!
Holder's a small figurine blazes bright and is gone.

<<20>>
```

</details>

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You brandish a small figurine.
Ok.
You feel better!
Ok.
Your a small figurine blazes bright and is gone.

<<121>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder brandishes a small figurine.
You feel better!
Holder's a small figurine blazes bright and is gone.

<<84>>
```

</details>

### Step 635: `Holder: wait_out`

Passes: stock 25 (prompt), port 25 (prompt) (ran 25).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 636: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 637: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 362, port 362.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 638: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 121/121  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1501  Exp: 10000
Armor: pierce: 79  bash: 66  slash: 68  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 8  Hunger: 41  Full: 19  Drunk: 3
Carry number: 20  Carry weight: 82
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'detect invis' modifies none by 0 for 19 hours with bits detect_invis, level 20.

<<20>>
```

</details>

### Step 639: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (9 lines).

<details><summary>output</summary>

```text
You are carrying:
     a buffalo water skin
     a small figurine
( 2) a wand of magic missiles
     a scroll of recall
     (Glowing) (Humming) a potion of divine protection
     a small demon's amulet

<<121>>
```

</details>

### Step 640: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (18 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer

<<121>>
```

</details>

### Step 641: `Harnessimp: stat char beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: beggar
Vnum: 3065  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 29977/30000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 400  Gold: 0  Silver: 0  Exp: 0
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

### Step 642: `Holder: remove figurine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<121>>
```

</details>

### Step 643: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Holder drops a buffalo water skin.
Holder drops a small figurine.
Holder drops a wand of magic missiles.
Holder drops a scroll of recall.
Holder drops a potion of divine protection.
Holder drops a wand of magic missiles.

<<20>>
```

</details>

#### Holder

Same on both (8 lines).

<details><summary>output</summary>

```text
You drop a buffalo water skin.
You drop a small figurine.
You drop a wand of magic missiles.
You drop a scroll of recall.
You drop a potion of divine protection.
You drop a wand of magic missiles.

<<121>>
```

</details>

#### Taker

Same on both (9 lines).

<details><summary>output</summary>

```text

Holder drops a buffalo water skin.
Holder drops a small figurine.
Holder drops a wand of magic missiles.
Holder drops a scroll of recall.
Holder drops a potion of divine protection.
Holder drops a wand of magic missiles.

<<84>>
```

</details>

### Step 644: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<84>>
```

</details>

### Step 645: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<84>>
```

</details>

### Step 646: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 647: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<84>>
```

</details>

### Step 648: `Harnessimp: rngseed 152009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 649: `Harnessimp: transfer Holder 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Holder

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder disappears in a mushroom cloud.

<<84>>
```

</details>

### Step 650: `Harnessimp: transfer Taker 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Taker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker arrives from a puff of smoke.

<<121>>
```

</details>

#### Taker

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Holder the Combatant is here.
(White Aura) A healer is here, selling spells.

<<84>>
```

</details>

### Step 651: `Harnessimp: goto 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
By the Temple Altar [Room 3054]
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Taker the Master of Touch is here.
Holder the Combatant is here.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<84>>
```

</details>

### Step 652: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<84>>
```

</details>

### Step 653: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<84>>
```

</details>

### Step 654: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<84>>
```

</details>

### Step 655: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<84>>
```

</details>

### Step 656: `Harnessimp: load obj 3083`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
The healer utters the words 'judicandus dies'.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!
The healer utters the words 'judicandus dies'.
You feel better!

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!
The healer utters the words 'judicandus dies'.

<<84>>
```

</details>

### Step 657: `Harnessimp: give potion Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a potion of cure light wounds to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a potion of cure light wounds.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a potion of cure light wounds to Holder.

<<84>>
```

</details>

### Step 658: `Harnessimp: load obj 3124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a long sword!

<<84>>
```

</details>

### Step 659: `Harnessimp: give long Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a long sword to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a long sword to Taker.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a long sword.

<<84>>
```

</details>

### Step 660: `Harnessimp: load obj 3030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<84>>
```

</details>

### Step 661: `Harnessimp: give torch Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a torch to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a torch.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a torch to Holder.

<<84>>
```

</details>

### Step 662: `Holder: look in pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
The donation pit holds:
     Nothing.

<<121>>
```

</details>

### Step 663: `Holder: put bread pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in the donation pit.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in the donation pit.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in the donation pit.

<<84>>
```

</details>

### Step 664: `Holder: put all.bread pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in the donation pit.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in the donation pit.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in the donation pit.

<<84>>
```

</details>

### Step 665: `Holder: put torch pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a torch in the donation pit.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a torch in the donation pit.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a torch in the donation pit.

<<84>>
```

</details>

### Step 666: `Holder: look in pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
The donation pit holds:
     a torch
( 2) a bread

<<121>>
```

</details>

### Step 667: `Holder: get all pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Don't be so greedy!

<<121>>
```

</details>

### Step 668: `Holder: get all.bread pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Don't be so greedy!

<<121>>
```

</details>

### Step 669: `Holder: get bread pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread from the donation pit.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bread from the donation pit.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a bread from the donation pit.

<<84>>
```

</details>

### Step 670: `Harnessimp: stat obj torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name(s): torch
Vnum: 3030  Format: new  Type: light  Resets: 2
Short description: a torch
Long description: A large torch.
Wear bits: take
Extra bits: none
Number: 1/1  Weight: 30/30/30 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 143
In room: 0  In object: the donation pit  Carried by: (none)  Wear_loc: -1
Values: 0 0 50 0 0

<<20>>
```

</details>

### Step 671: `Taker: put long pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker puts a long sword in the donation pit.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker puts a long sword in the donation pit.

<<121>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a long sword in the donation pit.

<<84>>
```

</details>

### Step 672: `Holder: get long pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not powerful enough to use it.

<<121>>
```

</details>

### Step 673: `Holder: get torch pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a torch from the donation pit.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a torch from the donation pit.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a torch from the donation pit.

<<91>>
```

</details>

### Step 674: `Harnessimp: stat obj torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name(s): torch
Vnum: 3030  Format: new  Type: light  Resets: 2
Short description: a torch
Long description: A large torch.
Wear bits: take
Extra bits: none
Number: 1/1  Weight: 30/30/30 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 0  In object: (none)  Carried by: Holder  Wear_loc: -1
Values: 0 0 50 0 0

<<20>>
```

</details>

### Step 675: `Holder: put potion pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder puts a potion of cure light wounds in the donation pit.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a potion of cure light wounds in the donation pit.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a potion of cure light wounds in the donation pit.

<<91>>
```

</details>

### Step 676: `Holder: get pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't take that.

<<121>>
```

</details>

### Step 677: `Holder: sacrifice pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
The donation pit is not an acceptable sacrifice.

<<121>>
```

</details>

### Step 678: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 228, port 228.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 679: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3054
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 121/121  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1501  Exp: 10000
Armor: pierce: 79  bash: 66  slash: 68  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 7  Hunger: 40  Full: 17  Drunk: 2
Carry number: 16  Carry weight: 73
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'detect invis' modifies none by 0 for 18 hours with bits detect_invis, level 19.

<<20>>
```

</details>

### Step 680: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
You are carrying:
     a torch
     a bread
     a small demon's amulet

<<121>>
```

</details>

### Step 681: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (18 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer

<<121>>
```

</details>

### Step 682: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3054
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 91/281  Mana: 112/158  Move: 223/274  Practices: 34
Lv: 30  Class: thief  Align: 0  Gold: 8  Silver: 69  Exp: 30000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 44  Full: 44  Drunk: 0
Carry number: 5  Carry weight: 13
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

### Step 683: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     Nothing.

<<91>>
```

</details>

### Step 684: `Taker: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (8 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue dagger
<held>              a brandy bottle

<<91>>
```

</details>

### Step 685: `Harnessimp: transfer Holder 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Holder

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder disappears in a mushroom cloud.

<<91>>
```

</details>

### Step 686: `Harnessimp: transfer Taker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Taker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker arrives from a puff of smoke.

<<121>>
```

</details>

#### Taker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Holder the Combatant is here.

<<91>>
```

</details>

### Step 687: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Taker the Master of Touch is here.
Holder the Combatant is here.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<91>>
```

</details>

### Step 688: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder drops a torch.
Holder drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a torch.
You drop a bread.

<<121>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder drops a torch.
Holder drops a bread.

<<91>>
```

</details>

### Step 689: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<91>>
```

</details>

### Step 690: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<91>>
```

</details>

### Step 691: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 692: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<91>>
```

</details>

### Step 693: `Harnessimp: rngseed 152010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 152010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 694: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<91>>
```

</details>

### Step 695: `Harnessimp: give bag Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bag to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bag.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bag to Holder.

<<91>>
```

</details>

### Step 696: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<91>>
```

</details>

### Step 697: `Harnessimp: give box Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a box to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a box.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a box to Holder.

<<91>>
```

</details>

### Step 698: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<91>>
```

</details>

### Step 699: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<91>>
```

</details>

### Step 700: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<91>>
```

</details>

### Step 701: `Harnessimp: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Holder.

<<91>>
```

</details>

### Step 702: `Harnessimp: load obj 3083`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<91>>
```

</details>

### Step 703: `Harnessimp: give potion Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a potion of cure light wounds to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a potion of cure light wounds.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a potion of cure light wounds to Holder.

<<91>>
```

</details>

### Step 704: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<91>>
```

</details>

### Step 705: `Harnessimp: give cap Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a leather cap to Holder.

<<91>>
```

</details>

### Step 706: `Harnessimp: load obj 3030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<91>>
```

</details>

### Step 707: `Harnessimp: give torch Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a torch to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a torch.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a torch to Holder.

<<91>>
```

</details>

### Step 708: `Holder: put bread box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder puts a bread in a box.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in a box.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a bread in a box.

<<91>>
```

</details>

### Step 709: `Holder: put potion box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a potion of cure light wounds in a box.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a potion of cure light wounds in a box.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a potion of cure light wounds in a box.

<<91>>
```

</details>

### Step 710: `Holder: put box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a box in a bag.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a box in a bag.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder puts a box in a bag.

<<91>>
```

</details>

### Step 711: `Holder: wear cap`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wears a leather cap on his head.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You wear a leather cap on your head.

<<121>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wears a leather cap on his head.

<<91>>
```

</details>

### Step 712: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You are carrying:
     a torch
     a bread
     a bag
     a small demon's amulet

<<121>>
```

</details>

### Step 713: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on head>      a leather cap
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer

<<121>>
```

</details>

### Step 714: `Holder: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a box

<<121>>
```

</details>

### Step 715: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 121/121  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1501  Exp: 10000
Armor: pierce: 77  bash: 62  slash: 64  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 7  Hunger: 40  Full: 17  Drunk: 2
Carry number: 19  Carry weight: 78
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'detect invis' modifies none by 0 for 18 hours with bits detect_invis, level 19.

<<20>>
```

</details>

### Step 716: `Holder: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<121>>
```

</details>

### Step 717: `Holder: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 718: `Holder: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder has left the game.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder has left the game.

<<91>>
```

</details>

### Step 719: `login Holder`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Holder: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder has entered the game.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder has entered the game.

<<91>>
```

</details>

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.
Taker the Master of Touch is here.
You have no unread notes.

<<121>>
```

</details>

### Step 720: `Holder: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<121>>
```

</details>

### Step 721: `Holder: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<121>>
```

</details>

### Step 722: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (7 lines).

<details><summary>output</summary>

```text
You are carrying:
     a torch
     a bread
     a bag
     a small demon's amulet

<<121>>
```

</details>

### Step 723: `Holder: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (19 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on head>      a leather cap
<worn on legs>      a pair of leather pants
<worn on feet>      a pair of leather boots
<worn on hands>     a pair of leather gloves
<worn on arms>      a pair of leather sleeves
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather girdle
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer

<<121>>
```

</details>

### Step 724: `Holder: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a box

<<121>>
```

</details>

### Step 725: `Holder: get box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a box from a bag.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder gets a box from a bag.

<<91>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a box from a bag.

<<121>>
```

</details>

### Step 726: `Holder: look in box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
A box holds:
     a potion of cure light wounds
     a bread

<<121>>
```

</details>

### Step 727: `Holder: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 88 gold, 1501 silver, and 10000 experience (1000 exp to level).

<<121>>
```

</details>

### Step 728: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 121/121  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 88  Silver: 1501  Exp: 10000
Armor: pierce: 77  bash: 62  slash: 64  magic: 93
Hit: 3  Dam: 2  Saves: -3  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 7  Hunger: 40  Full: 17  Drunk: 2
Carry number: 19  Carry weight: 78
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'detect invis' modifies none by 0 for 18 hours with bits detect_invis, level 19.

<<20>>
```

</details>

### Step 729: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 491, port 491.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 730: `Harnessimp: transfer Holder 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Holder disappears in a mushroom cloud.
Holder arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

Holder disappears in a mushroom cloud.
Holder arrives from a puff of smoke.

<<91>>
```

</details>

#### Holder

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.
Taker the Master of Touch is here.

<<121>>
```

</details>

### Step 731: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Holder drops a box.
Holder drops a torch.
Holder drops a bread.
Holder drops a bag.

<<20>>
```

</details>

#### Taker

Same on both (7 lines).

<details><summary>output</summary>

```text

Holder drops a box.
Holder drops a torch.
Holder drops a bread.
Holder drops a bag.

<<91>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
You drop a box.
You drop a torch.
You drop a bread.
You drop a bag.

<<121>>
```

</details>

### Step 732: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<91>>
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

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<91>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<121>>
```

</details>

### Step 734: `Holder: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (2 lines).

<details><summary>output</summary>

```text

<<121>>
```

</details>

### Step 735: `Taker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<91>>
```

</details>

### Step 736: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Notes

- No difference. Every rngcheck equal.
