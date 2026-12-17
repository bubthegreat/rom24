# Differential run: `notes`

| | |
|---|---|
| Scenario | `notes` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 4 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 9, 12, 15, 18, 267, 275, 278, 281, 284, 287, 290, 330, 333, 336, 364, 367 |
| Steps | 382, 567 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Quillon | 13 / 13 |  | telnet |
| 7 | Quillon: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | Quillon: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 9 | login Perusa | 13 / 13 |  | telnet |
| 10 | Perusa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Perusa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Witnessa | 13 / 13 |  | telnet |
| 13 | Witnessa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Witnessa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | login Clansa | 13 / 13 |  | telnet |
| 16 | Clansa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Clansa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | login Heraldo | 13 / 13 |  | telnet |
| 19 | Heraldo: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Heraldo: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: rngseed 170000 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: advance Heraldo 53 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: guild Clansa rom | 1 (prompt) / 1 (prompt) |  | 2 allowed, timing |
| 25 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 211 / 211 | same |
| 26 | Harnessimp: rngseed 170001 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Quillon: note | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Quillon: note list | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Quillon: note read | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Quillon: note show | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Quillon: note remove 0 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Quillon: idea | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Quillon: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Quillon: idea read | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Quillon: idea show | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Quillon: idea remove 0 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Quillon: news | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Quillon: news list | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Quillon: news read | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Quillon: news show | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Quillon: news remove 0 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Quillon: changes | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Quillon: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Quillon: changes read | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Quillon: changes show | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Quillon: changes remove 0 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Quillon: penalty | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Heraldo: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Heraldo: penalty read | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Quillon: unread | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17 / 17 | same |
| 52 | Harnessimp: rngseed 170002 | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Quillon: note show | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Quillon: note - | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Quillon: note show | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Quillon: note to Perusa Witnessa | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Quillon: note subject Plans for the~weekend | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Quillon: note + First line of the note. | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Quillon: note + Second line, with a tilde~here. | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Quillon: note + A line to take back. | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Quillon: note show | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Quillon: note - | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Quillon: note show | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Quillon: idea show | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Quillon: idea post | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Quillon: idea + An idea line. | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Quillon: idea subject An idea | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Quillon: idea to all | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Quillon: idea - | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Quillon: news show | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Quillon: note format | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Quillon: note forward 0 Perusa | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Quillon: note bogus | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Quillon: note show | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Quillon: note list | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Quillon: unread | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Quillon: note to all | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Quillon: note subject For everyone | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Quillon: note + Hello, all. | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Quillon: note send | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Quillon: note to rom | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Quillon: note subject Clan business | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Quillon: note + Rom only. | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Quillon: note to immortal | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Quillon: note subject To the gods | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Quillon: note + Immortals only. | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Quillon: note to Perusa | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Quillon: note subject Clear me | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Quillon: note + gone | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Quillon: note clear | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Quillon: note show | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Quillon: note clear | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Quillon: note list | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 56 / 56 | same |
| 101 | Harnessimp: rngseed 170003 | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Perusa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Perusa: note read | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Perusa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Perusa: note | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Perusa: note read | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Perusa: note read 1 | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Perusa: note read 7 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Perusa: note read abc | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Perusa: note read - | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Perusa: note read + | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Perusa: note read ~ | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Perusa: note read 0␠ | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Perusa: note read all | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Perusa: note read n | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Clansa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Clansa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Clansa: note read | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Clansa: note read | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Clansa: note read 1 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Witnessa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Witnessa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: unread | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: note list | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: note read 1 | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Heraldo: unread | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Heraldo: note list | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 131 | Harnessimp: rngseed 170004 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: note remove - | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: note delete | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: note delete 9 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: note delete 1 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: note list | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Quillon: note delete 0 | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Quillon: note list | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Perusa: note remove | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Perusa: note remove 9 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Perusa: note remove 0 | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Perusa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Witnessa: note read 0 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Quillon: note read 0 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Witnessa: note remove 1 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Witnessa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 148 | Harnessimp: rngseed 170005 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Quillon: idea to all | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Quillon: idea subject An idea | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Quillon: idea + Let us build a tower. | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Quillon: idea post | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Quillon: idea to all | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Quillon: idea subject A second idea | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Quillon: idea + And a moat. | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Quillon: idea post | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Quillon: idea to all | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Quillon: idea subject A third idea | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Quillon: idea + Take this one back. | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Quillon: idea post | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Quillon: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Quillon: idea remove 2 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Perusa: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Perusa: idea read | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Perusa: idea | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Perusa: idea read 5 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Quillon: news + A mortal's news. | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Quillon: news to all | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Heraldo: news to all | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Heraldo: news subject Big news | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Heraldo: news + The tower is built. | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Heraldo: news post | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Heraldo: news to all | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Heraldo: news subject More news | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Heraldo: news + The moat is dug. | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Heraldo: news post | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Perusa: news list | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Perusa: news read | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Perusa: news | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Perusa: news | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Heraldo: changes + A change. | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Heraldo: changes subject x | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: changes to all | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: changes subject A change | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: changes + Fixed a bug. | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: changes post | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: changes to all | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: changes subject Another change | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: changes + Fixed two bugs. | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: changes post | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Perusa: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Perusa: changes read | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Heraldo: penalty to immortal | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Heraldo: penalty subject Quillon | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Heraldo: penalty + Warned for spam. | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Heraldo: penalty post | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: unread | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Heraldo: penalty to immortal | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Heraldo: penalty subject Perusa | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Heraldo: penalty + Warned for noise. | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Heraldo: penalty post | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: unread | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Heraldo: unread | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: penalty read | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: penalty read 1 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Perusa: penalty | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Perusa: news catchup | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Perusa: idea catchup | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Perusa: note catchup | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Perusa: changes catchup | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Perusa: news list | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Witnessa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 225 | Harnessimp: rngseed 170006 | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Quillon: note to Perusa | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Quillon: note subject A long note | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Quillon: note + Line 01 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Quillon: note + Line 02 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Quillon: note + Line 03 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Quillon: note + Line 04 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Quillon: note + Line 05 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Quillon: note + Line 06 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Quillon: note + Line 07 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Quillon: note + Line 08 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Quillon: note + Line 09 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Quillon: note + Line 10 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Quillon: note + Line 11 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Quillon: note + Line 12 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Quillon: note + Line 13 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Quillon: note + Line 14 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Quillon: note + Line 15 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Quillon: note + Line 16 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Quillon: note + Line 17 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Quillon: note + Line 18 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Quillon: note + Line 19 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Quillon: note + Line 20 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Quillon: note + Line 21 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Quillon: note + Line 22 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Quillon: note + Line 23 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Quillon: note + Line 24 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Quillon: note + Line 25 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Quillon: note + Line 26 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Quillon: note + Line 27 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabc… | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Quillon: note clear | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 36 / 36 | same |
| 257 | Harnessimp: rngseed 170007 | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Perusa: quit | 1 (closed) / 1 (closed) |  | same |
| 259 | Quillon: note to Perusa | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Quillon: note subject While you were away | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Quillon: note + Welcome back. | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Quillon: idea to all | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Quillon: idea subject An idea for later | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Quillon: idea + A bridge. | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Quillon: idea post | 1 (prompt) / 1 (prompt) |  | same |
| 267 | login Perusa | 5 / 5 |  | telnet |
| 268 | Perusa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Perusa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Perusa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19 / 19 | same |
| 273 | Harnessimp: reboot | 1 (closed) / 1 (closed) |  | same |
| 274 | restart | 0 / 0 |  | same |
| 275 | login Harnessimp | 6 / 6 |  | telnet |
| 276 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: rngseed 170008 | 1 (prompt) / 1 (prompt) |  | same |
| 278 | login Quillon | 5 / 5 |  | telnet |
| 279 | Quillon: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Quillon: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 281 | login Perusa | 5 / 5 |  | telnet |
| 282 | Perusa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Perusa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 284 | login Witnessa | 5 / 5 |  | telnet |
| 285 | Witnessa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Witnessa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 287 | login Clansa | 5 / 5 |  | telnet |
| 288 | Clansa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Clansa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 290 | login Heraldo | 6 / 6 |  | telnet |
| 291 | Heraldo: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Heraldo: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: note list | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: news list | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Quillon: note list | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Quillon: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Quillon: news list | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Quillon: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Perusa: note list | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 302 | Perusa: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Perusa: news list | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Perusa: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Witnessa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Witnessa: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Witnessa: news list | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Witnessa: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Clansa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Clansa: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Clansa: news list | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Clansa: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Heraldo: note list | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Heraldo: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Heraldo: news list | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Heraldo: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Heraldo: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Witnessa: note read 0 | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 320 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Perusa: idea read | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Quillon: note to all | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Quillon: note subject After the reboot | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Quillon: note + Still posting. | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 69 / 69 | same |
| 328 | Harnessimp: reboot | 1 (closed) / 1 (closed) |  | same |
| 329 | restart | 0 / 0 |  | same |
| 330 | login Harnessimp | 6 / 6 |  | telnet |
| 331 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: rngseed 170009 | 1 (prompt) / 1 (prompt) |  | same |
| 333 | login Quillon | 5 / 5 |  | telnet |
| 334 | Quillon: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Quillon: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 336 | login Perusa | 5 / 5 |  | telnet |
| 337 | Perusa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Perusa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: note list | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: news list | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Quillon: note list | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Quillon: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Quillon: news list | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Quillon: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Perusa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Perusa: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Perusa: news list | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Perusa: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Quillon: note to all | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Quillon: note subject Day fifteen | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Quillon: note + A fresh note. | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Quillon: note post | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Quillon: idea to all | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Quillon: idea subject A fresh idea | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Quillon: idea + A tower of ivory. | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Quillon: idea post | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Perusa: unread | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 362 | Harnessimp: reboot | 1 (closed) / 1 (closed) |  | same |
| 363 | restart | 0 / 0 |  | same |
| 364 | login Harnessimp | 6 / 6 |  | telnet |
| 365 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: rngseed 170010 | 1 (prompt) / 1 (prompt) |  | same |
| 367 | login Perusa | 5 / 5 |  | telnet |
| 368 | Perusa: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Perusa: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: note list | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: news list | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Perusa: note list | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Perusa: idea list | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Perusa: news list | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Perusa: changes list | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: penalty list | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Perusa: note read | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Perusa: idea read | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19 / 19 | same |
| 382 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Quillon`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Quillon: stock WILL ECHO after 'Give me a password for Quillon: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Quillon: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Quillon has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Quillon (Y/N)? New character.
Give me a password for Quillon:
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

### Step 7: `Quillon: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `Quillon: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 9: `login Perusa`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Perusa: stock WILL ECHO after 'Give me a password for Perusa: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Perusa: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Perusa (Y/N)? New character.
Give me a password for Perusa:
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
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 10: `Perusa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 11: `Perusa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 12: `login Witnessa`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Witnessa: stock WILL ECHO after 'Give me a password for Witnessa: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Witnessa: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Witnessa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Witnessa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Witnessa has entered the game.

<<20>>
```

</details>

#### Witnessa

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Witnessa (Y/N)? New character.
Give me a password for Witnessa:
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
Perusa the Swordpupil is here.
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Witnessa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `Witnessa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 15: `login Clansa`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Clansa: stock WILL ECHO after 'Give me a password for Clansa: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Clansa: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Clansa

Same on both (48 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Clansa (Y/N)? New character.
Give me a password for Clansa:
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
Witnessa the Swordpupil is here.
Perusa the Swordpupil is here.
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 16: `Clansa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 17: `Clansa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 18: `login Heraldo`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Heraldo: stock WILL ECHO after 'Give me a password for Heraldo: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Heraldo: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Heraldo

Same on both (49 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Heraldo (Y/N)? New character.
Give me a password for Heraldo:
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
Clansa the Swordpupil is here.
Witnessa the Swordpupil is here.
Perusa the Swordpupil is here.
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 19: `Heraldo: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 20: `Heraldo: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 21: `Harnessimp: rngseed 170000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 22: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 23: `Harnessimp: advance Heraldo 53`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Heraldo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 53.

<<20>>
```

</details>

### Step 24: `Harnessimp: guild Clansa rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

Timing hunk 24.1 (Clansa): stock `no output`, port `output at passes 1`: allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They are now a member of clan Rom.

<<20>>
```

</details>

#### Clansa

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre></pre></td><td><pre>
You are now a member of clan Rom.

&lt;&lt;20&gt;&gt;␠</pre></td></tr></table>

```diff
@@ hunk 24.2 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild 224-225 builds the new member's message but never sends it. @@
+You are now a member of clan Rom.
+
+<<20>>␠
```

### Step 25: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 211, port 211.
RNG trace: 52671 draws in 14166 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 26: `Harnessimp: rngseed 170001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 27: `Quillon: note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 28: `Quillon: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no notes for you.

<<20>>
```

</details>

### Step 29: `Quillon: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 30: `Quillon: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no note in progress.

<<20>>
```

</details>

### Step 31: `Quillon: note remove 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
There aren't that many notes.
<<20>>
```

</details>

### Step 32: `Quillon: idea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread ideas.

<<20>>
```

</details>

### Step 33: `Quillon: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no ideas for you.

<<20>>
```

</details>

### Step 34: `Quillon: idea read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread ideas.

<<20>>
```

</details>

### Step 35: `Quillon: idea show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no note in progress.

<<20>>
```

</details>

### Step 36: `Quillon: idea remove 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
There aren't that many ideas.
<<20>>
```

</details>

### Step 37: `Quillon: news`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread news.

<<20>>
```

</details>

### Step 38: `Quillon: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
There is no news for you.

<<20>>
```

</details>

### Step 39: `Quillon: news read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread news.

<<20>>
```

</details>

### Step 40: `Quillon: news show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
You aren't high enough level to write news.
<<20>>
```

</details>

### Step 41: `Quillon: news remove 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
There aren't that many news.
<<20>>
```

</details>

### Step 42: `Quillon: changes`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread changes.

<<20>>
```

</details>

### Step 43: `Quillon: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no changes for you.

<<20>>
```

</details>

### Step 44: `Quillon: changes read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread changes.

<<20>>
```

</details>

### Step 45: `Quillon: changes show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
You aren't high enough level to write changes.
<<20>>
```

</details>

### Step 46: `Quillon: changes remove 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
There aren't that many changes.
<<20>>
```

</details>

### Step 47: `Quillon: penalty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 48: `Heraldo: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no penalties for you.

<<20>>
```

</details>

### Step 49: `Heraldo: penalty read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread penalties.

<<20>>
```

</details>

### Step 50: `Quillon: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 51: `Harnessimp: rngstat`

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

### Step 52: `Harnessimp: rngseed 170002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 53: `Quillon: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no note in progress.

<<20>>
```

</details>

### Step 54: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no note in progress.

<<20>>
```

</details>

### Step 55: `Quillon: note -`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
No lines left to remove.

<<20>>
```

</details>

### Step 56: `Quillon: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text
Quillon:
To:

<<20>>
```

</details>

### Step 57: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You need to provide a recipient (name, all, or immortal).

<<20>>
```

</details>

### Step 58: `Quillon: note to Perusa Witnessa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 59: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You need to provide a subject.

<<20>>
```

</details>

### Step 60: `Quillon: note subject Plans for the~weekend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 61: `Quillon: note + First line of the note.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 62: `Quillon: note + Second line, with a tilde~here.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 63: `Quillon: note + A line to take back.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 64: `Quillon: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (7 lines).

<details><summary>output</summary>

```text
Quillon: Plans for the-weekend
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.
A line to take back.

<<20>>
```

</details>

### Step 65: `Quillon: note -`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 66: `Quillon: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (6 lines).

<details><summary>output</summary>

```text
Quillon: Plans for the-weekend
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 67: `Quillon: idea show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't working on that kind of note.

<<20>>
```

</details>

### Step 68: `Quillon: idea post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't working on that kind of note.

<<20>>
```

</details>

### Step 69: `Quillon: idea + An idea line.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You already have a different note in progress.

<<20>>
```

</details>

### Step 70: `Quillon: idea subject An idea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You already have a different note in progress.

<<20>>
```

</details>

### Step 71: `Quillon: idea to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You already have a different note in progress.

<<20>>
```

</details>

### Step 72: `Quillon: idea -`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You already have a different note in progress.

<<20>>
```

</details>

### Step 73: `Quillon: news show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
You aren't high enough level to write news.
<<20>>
```

</details>

### Step 74: `Quillon: note format`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<20>>
```

</details>

### Step 75: `Quillon: note forward 0 Perusa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<20>>
```

</details>

### Step 76: `Quillon: note bogus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<20>>
```

</details>

### Step 77: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 78: `Quillon: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no note in progress.

<<20>>
```

</details>

### Step 79: `Quillon: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: Plans for the-weekend

<<20>>
```

</details>

### Step 80: `Quillon: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 81: `Quillon: note to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 82: `Quillon: note subject For everyone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 83: `Quillon: note + Hello, all.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 84: `Quillon: note send`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 85: `Quillon: note to rom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 86: `Quillon: note subject Clan business`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 87: `Quillon: note + Rom only.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 88: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 89: `Quillon: note to immortal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 90: `Quillon: note subject To the gods`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 91: `Quillon: note + Immortals only.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 92: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 93: `Quillon: note to Perusa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 94: `Quillon: note subject Clear me`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 95: `Quillon: note + gone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 96: `Quillon: note clear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 97: `Quillon: note show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no note in progress.

<<20>>
```

</details>

### Step 98: `Quillon: note clear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 99: `Quillon: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: Plans for the-weekend
[  1 ] Quillon: For everyone
[  2 ] Quillon: Clan business
[  3 ] Quillon: To the gods

<<20>>
```

</details>

### Step 100: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 56, port 56.
RNG trace: 73 draws in 73 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 101: `Harnessimp: rngseed 170003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 102: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 2 new notes waiting.

<<20>>
```

</details>

### Step 103: `Perusa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: Plans for the-weekend
[  1N] Quillon: For everyone

<<20>>
```

</details>

### Step 104: `Perusa: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (7 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 105: `Perusa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: Plans for the-weekend
[  1N] Quillon: For everyone

<<20>>
```

</details>

### Step 106: `Perusa: note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Quillon: For everyone
Tue Nov 14 22:14:00 2023
To: all
Hello, all.

<<20>>
```

</details>

### Step 107: `Perusa: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 108: `Perusa: note read 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Quillon: For everyone
Tue Nov 14 22:14:00 2023
To: all
Hello, all.

<<20>>
```

</details>

### Step 109: `Perusa: note read 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There aren't that many notes.

<<20>>
```

</details>

### Step 110: `Perusa: note read abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Read which number?

<<20>>
```

</details>

### Step 111: `Perusa: note read -`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (7 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 112: `Perusa: note read +`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (7 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 113: `Perusa: note read ~`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (7 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 114: `Perusa: note read 0 `

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Read which number?

<<20>>
```

</details>

### Step 115: `Perusa: note read all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (7 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 116: `Perusa: note read n`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 117: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 118: `Clansa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 2 new notes waiting.

<<20>>
```

</details>

### Step 119: `Clansa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: For everyone
[  1N] Quillon: Clan business

<<20>>
```

</details>

### Step 120: `Clansa: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0] Quillon: For everyone
Tue Nov 14 22:14:00 2023
To: all
Hello, all.

<<20>>
```

</details>

### Step 121: `Clansa: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Quillon: Clan business
Tue Nov 14 22:14:01 2023
To: rom
Rom only.

<<20>>
```

</details>

### Step 122: `Clansa: note read 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Quillon: Clan business
Tue Nov 14 22:14:01 2023
To: rom
Rom only.

<<20>>
```

</details>

### Step 123: `Witnessa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 2 new notes waiting.

<<20>>
```

</details>

### Step 124: `Witnessa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: Plans for the-weekend
[  1N] Quillon: For everyone

<<20>>
```

</details>

### Step 125: `Harnessimp: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 2 new notes waiting.

<<20>>
```

</details>

### Step 126: `Harnessimp: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: For everyone
[  1N] Quillon: To the gods

<<20>>
```

</details>

### Step 127: `Harnessimp: note read 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Quillon: To the gods
Tue Nov 14 22:14:02 2023
To: immortal
Immortals only.

<<20>>
```

</details>

### Step 128: `Heraldo: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 2 new notes waiting.

<<20>>
```

</details>

### Step 129: `Heraldo: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: For everyone
[  1N] Quillon: To the gods

<<20>>
```

</details>

### Step 130: `Harnessimp: rngstat`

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

### Step 131: `Harnessimp: rngseed 170004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 132: `Harnessimp: note remove -`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 133: `Harnessimp: note delete`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Note delete which number?

<<20>>
```

</details>

### Step 134: `Harnessimp: note delete 9`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
There aren't that many notes.
<<20>>
```

</details>

### Step 135: `Harnessimp: note delete 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 136: `Harnessimp: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: For everyone

<<20>>
```

</details>

### Step 137: `Quillon: note delete 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<20>>
```

</details>

### Step 138: `Quillon: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: Plans for the-weekend
[  1 ] Quillon: For everyone
[  2 ] Quillon: Clan business

<<20>>
```

</details>

### Step 139: `Perusa: note remove`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Note remove which number?

<<20>>
```

</details>

### Step 140: `Perusa: note remove 9`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (2 lines).

<details><summary>output</summary>

```text
There aren't that many notes.
<<20>>
```

</details>

### Step 141: `Perusa: note remove 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 142: `Perusa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: For everyone

<<20>>
```

</details>

### Step 143: `Witnessa: note read 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (7 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 144: `Quillon: note read 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (7 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: witnessa
First line of the note.
Second line, with a tilde-here.

<<20>>
```

</details>

### Step 145: `Witnessa: note remove 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 146: `Witnessa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: Plans for the-weekend
[  1N] Quillon: For everyone

<<20>>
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

### Step 148: `Harnessimp: rngseed 170005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 149: `Quillon: idea to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 150: `Quillon: idea subject An idea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 151: `Quillon: idea + Let us build a tower.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 152: `Quillon: idea post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 154: `Quillon: idea to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 155: `Quillon: idea subject A second idea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 156: `Quillon: idea + And a moat.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 157: `Quillon: idea post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 158: `Quillon: idea to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 159: `Quillon: idea subject A third idea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 160: `Quillon: idea + Take this one back.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 161: `Quillon: idea post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 162: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 3 unread ideas to peruse.

<<20>>
```

</details>

### Step 163: `Quillon: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: An idea
[  1 ] Quillon: A second idea
[  2 ] Quillon: A third idea

<<20>>
```

</details>

### Step 164: `Quillon: idea remove 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 165: `Perusa: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: An idea
[  1N] Quillon: A second idea

<<20>>
```

</details>

### Step 166: `Perusa: idea read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0] Quillon: An idea
Tue Nov 14 22:14:17 2023
To: all
Let us build a tower.

<<20>>
```

</details>

### Step 167: `Perusa: idea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Quillon: A second idea
Tue Nov 14 22:14:18 2023
To: all
And a moat.

<<20>>
```

</details>

### Step 168: `Perusa: idea read 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There aren't that many ideas.

<<20>>
```

</details>

### Step 169: `Quillon: news + A mortal's news.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
You aren't high enough level to write news.
<<20>>
```

</details>

### Step 170: `Quillon: news to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text
You aren't high enough level to write news.
<<20>>
```

</details>

### Step 171: `Heraldo: news to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 172: `Heraldo: news subject Big news`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 173: `Heraldo: news + The tower is built.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 174: `Heraldo: news post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 175: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There is 1 new news article waiting.

<<20>>
```

</details>

### Step 176: `Heraldo: news to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 177: `Heraldo: news subject More news`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 178: `Heraldo: news + The moat is dug.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 179: `Heraldo: news post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 180: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There are 2 new news articles waiting.

<<20>>
```

</details>

### Step 181: `Perusa: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 182: `Perusa: news read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0] Heraldo: Big news
Tue Nov 14 22:14:22 2023
To: all
The tower is built.

<<20>>
```

</details>

### Step 183: `Perusa: news`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Heraldo: More news
Tue Nov 14 22:14:23 2023
To: all
The moat is dug.

<<20>>
```

</details>

### Step 184: `Perusa: news`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread news.

<<20>>
```

</details>

### Step 185: `Heraldo: changes + A change.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (2 lines).

<details><summary>output</summary>

```text
You aren't high enough level to write changes.
<<30>>
```

</details>

### Step 186: `Heraldo: changes subject x`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (2 lines).

<details><summary>output</summary>

```text
You aren't high enough level to write changes.
<<30>>
```

</details>

### Step 187: `Harnessimp: changes to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 188: `Harnessimp: changes subject A change`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 189: `Harnessimp: changes + Fixed a bug.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 190: `Harnessimp: changes post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 191: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There is 1 change waiting to be read.

<<20>>
```

</details>

### Step 192: `Harnessimp: changes to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 193: `Harnessimp: changes subject Another change`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 194: `Harnessimp: changes + Fixed two bugs.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 195: `Harnessimp: changes post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 196: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There are 2 changes waiting to be read.

<<20>>
```

</details>

### Step 197: `Perusa: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Harnessimp: A change
[  1N] Harnessimp: Another change

<<20>>
```

</details>

### Step 198: `Perusa: changes read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0] Harnessimp: A change
Tue Nov 14 22:14:26 2023
To: all
Fixed a bug.

<<20>>
```

</details>

### Step 199: `Heraldo: penalty to immortal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 200: `Heraldo: penalty subject Quillon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 201: `Heraldo: penalty + Warned for spam.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 202: `Heraldo: penalty post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 203: `Harnessimp: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
There are 2 new news articles waiting.
You have 2 unread ideas to peruse.
1 penalty has been added.

<<20>>
```

</details>

### Step 204: `Heraldo: penalty to immortal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 205: `Heraldo: penalty subject Perusa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 206: `Heraldo: penalty + Warned for noise.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

### Step 207: `Heraldo: penalty post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 208: `Harnessimp: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
There are 2 new news articles waiting.
You have 2 unread ideas to peruse.
2 penalties have been added.

<<20>>
```

</details>

### Step 209: `Heraldo: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (5 lines).

<details><summary>output</summary>

```text
There are 2 changes waiting to be read.
You have 1 new note waiting.
You have 2 unread ideas to peruse.

<<30>>
```

</details>

### Step 210: `Harnessimp: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Quillon
[  1N] Heraldo: Perusa

<<20>>
```

</details>

### Step 211: `Harnessimp: penalty read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0] Heraldo: Quillon
Tue Nov 14 22:14:29 2023
To: immortal
Warned for spam.

<<20>>
```

</details>

### Step 212: `Harnessimp: penalty read 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[  1] Heraldo: Perusa
Tue Nov 14 22:14:30 2023
To: immortal
Warned for noise.

<<20>>
```

</details>

### Step 213: `Perusa: penalty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 214: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There is 1 change waiting to be read.

<<20>>
```

</details>

### Step 215: `Perusa: news catchup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 216: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There is 1 change waiting to be read.

<<20>>
```

</details>

### Step 217: `Perusa: idea catchup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 218: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There is 1 change waiting to be read.

<<20>>
```

</details>

### Step 219: `Perusa: note catchup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Perusa: changes catchup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no unread notes.

<<20>>
```

</details>

### Step 222: `Perusa: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Big news
[  1 ] Heraldo: More news

<<20>>
```

</details>

### Step 223: `Witnessa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (6 lines).

<details><summary>output</summary>

```text
There are 2 new news articles waiting.
There are 2 changes waiting to be read.
You have 1 new note waiting.
You have 2 unread ideas to peruse.

<<20>>
```

</details>

### Step 224: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 99, port 99.
RNG trace: 99 draws in 94 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 225: `Harnessimp: rngseed 170006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 226: `Quillon: note to Perusa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 227: `Quillon: note subject A long note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 228: `Quillon: note + Line 01 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 229: `Quillon: note + Line 02 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 230: `Quillon: note + Line 03 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 231: `Quillon: note + Line 04 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 232: `Quillon: note + Line 05 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 233: `Quillon: note + Line 06 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 234: `Quillon: note + Line 07 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 235: `Quillon: note + Line 08 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 236: `Quillon: note + Line 09 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 237: `Quillon: note + Line 10 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 238: `Quillon: note + Line 11 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 239: `Quillon: note + Line 12 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 240: `Quillon: note + Line 13 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 241: `Quillon: note + Line 14 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 242: `Quillon: note + Line 15 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 243: `Quillon: note + Line 16 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 244: `Quillon: note + Line 17 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 245: `Quillon: note + Line 18 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 246: `Quillon: note + Line 19 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 247: `Quillon: note + Line 20 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 248: `Quillon: note + Line 21 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 249: `Quillon: note + Line 22 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 250: `Quillon: note + Line 23 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 251: `Quillon: note + Line 24 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 252: `Quillon: note + Line 25 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 253: `Quillon: note + Line 26 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 254: `Quillon: note + Line 27 abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Note too long.

<<20>>
```

</details>

### Step 255: `Quillon: note clear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 256: `Harnessimp: rngstat`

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

### Step 257: `Harnessimp: rngseed 170007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 258: `Perusa: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Perusa has left the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has left the game.

<<20>>
```

</details>

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has left the game.

<<20>>
```

</details>

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has left the game.

<<20>>
```

</details>

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has left the game.

<<30>>
```

</details>

### Step 259: `Quillon: note to Perusa`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 260: `Quillon: note subject While you were away`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 261: `Quillon: note + Welcome back.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 262: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 263: `Quillon: idea to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 264: `Quillon: idea subject An idea for later`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 265: `Quillon: idea + A bridge.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 266: `Quillon: idea post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 267: `login Perusa`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Perusa: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<30>>
```

</details>

#### Perusa

Same on both (24 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Heraldo the Angel of War is here.
Clansa the Swordpupil is here.
Witnessa the Swordpupil is here.
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have 1 new note waiting.
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 268: `Perusa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 269: `Perusa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 270: `Perusa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: For everyone
[  1N] Quillon: While you were away

<<20>>
```

</details>

### Step 271: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
You have 1 new note waiting.
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 272: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19, port 19.
RNG trace: 37 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 273: `Harnessimp: reboot`

Passes: stock 1 (closed), port 1 (closed) (ran 1).
Each server exited by itself: stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> Reboot by Harnessimp.
[connection closed]

```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

### Step 274: `restart`

Passes: stock 0, port 0 (ran 0).
RNG trace: 0 draws in 0 lines on both, the same.
Both servers booted again on the data the last run left, with epoch 1700000089 and seed 7.

No output.

### Step 275: `login Harnessimp`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Harnessimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (32 lines).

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
There are 2 new news articles waiting.
You have 3 unread ideas to peruse.

<<20>>
```

</details>

### Step 276: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 277: `Harnessimp: rngseed 170008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 278: `login Quillon`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Quillon: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Quillon has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (20 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Harnessimp the Swordpupil is here.
There are 2 new news articles waiting.
There are 2 changes waiting to be read.

<<20>>
```

</details>

### Step 279: `Quillon: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 280: `Quillon: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 281: `login Perusa`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Perusa: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (21 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have 1 new note waiting.
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 282: `Perusa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 283: `Perusa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 284: `login Witnessa`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Witnessa: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Witnessa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Witnessa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Witnessa has entered the game.

<<20>>
```

</details>

#### Witnessa

Same on both (24 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Perusa the Swordpupil is here.
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
There are 2 new news articles waiting.
There are 2 changes waiting to be read.
You have 1 new note waiting.
You have 3 unread ideas to peruse.

<<20>>
```

</details>

### Step 285: `Witnessa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 286: `Witnessa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 287: `login Clansa`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Clansa: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Clansa has entered the game.

<<20>>
```

</details>

#### Clansa

Same on both (24 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Witnessa the Swordpupil is here.
Perusa the Swordpupil is here.
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
There are 2 new news articles waiting.
There are 2 changes waiting to be read.
You have 3 unread ideas to peruse.

<<20>>
```

</details>

### Step 288: `Clansa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 289: `Clansa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 290: `login Heraldo`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Heraldo: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text

Heraldo has entered the game.

<<20>>
```

</details>

#### Heraldo

Same on both (38 lines).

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
Clansa the Swordpupil is here.
Witnessa the Swordpupil is here.
Perusa the Swordpupil is here.
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
There are 2 changes waiting to be read.
You have 1 new note waiting.
You have 3 unread ideas to peruse.

<<30>>
```

</details>

### Step 291: `Heraldo: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<30>>
```

</details>

### Step 292: `Heraldo: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<30>>
```

</details>

### Step 293: `Harnessimp: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: For everyone

<<20>>
```

</details>

### Step 294: `Harnessimp: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: An idea
[  1N] Quillon: A second idea
[  2N] Quillon: An idea for later

<<20>>
```

</details>

### Step 295: `Harnessimp: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 296: `Harnessimp: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Harnessimp: A change
[  1 ] Harnessimp: Another change

<<20>>
```

</details>

### Step 297: `Quillon: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: Plans for the-weekend
[  1 ] Quillon: For everyone
[  2 ] Quillon: Clan business
[  3 ] Quillon: While you were away

<<20>>
```

</details>

### Step 298: `Quillon: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: An idea
[  1 ] Quillon: A second idea
[  2 ] Quillon: An idea for later

<<20>>
```

</details>

### Step 299: `Quillon: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 300: `Quillon: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Harnessimp: A change
[  1N] Harnessimp: Another change

<<20>>
```

</details>

### Step 301: `Perusa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[  0 ] Quillon: Plans for the-weekend
[  1 ] Quillon: For everyone
[  2N] Quillon: While you were away

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[  0 ] Quillon: For everyone
[  1N] Quillon: While you were away

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 301.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "A recipient's `note remove` persists." Stock note.c note_remove 395-416 changes the recipient list in memory only, and load_thread reads the old list back at the next boot, so Perusa sees the note again. @@
-[  0 ] Quillon: Plans for the-weekend
-[  1 ] Quillon: For everyone
-[  2N] Quillon: While you were away
+[  0 ] Quillon: For everyone
+[  1N] Quillon: While you were away
```

### Step 302: `Perusa: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: An idea
[  1 ] Quillon: A second idea
[  2N] Quillon: An idea for later

<<20>>
```

</details>

### Step 303: `Perusa: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Big news
[  1 ] Heraldo: More news

<<20>>
```

</details>

### Step 304: `Perusa: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Harnessimp: A change
[  1 ] Harnessimp: Another change

<<20>>
```

</details>

### Step 305: `Witnessa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: Plans for the-weekend
[  1N] Quillon: For everyone

<<20>>
```

</details>

### Step 306: `Witnessa: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: An idea
[  1N] Quillon: A second idea
[  2N] Quillon: An idea for later

<<20>>
```

</details>

### Step 307: `Witnessa: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 308: `Witnessa: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Harnessimp: A change
[  1N] Harnessimp: Another change

<<20>>
```

</details>

### Step 309: `Clansa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: For everyone
[  1 ] Quillon: Clan business

<<20>>
```

</details>

### Step 310: `Clansa: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: An idea
[  1N] Quillon: A second idea
[  2N] Quillon: An idea for later

<<20>>
```

</details>

### Step 311: `Clansa: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 312: `Clansa: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Harnessimp: A change
[  1N] Harnessimp: Another change

<<20>>
```

</details>

### Step 313: `Heraldo: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: For everyone

<<30>>
```

</details>

### Step 314: `Heraldo: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: An idea
[  1N] Quillon: A second idea
[  2N] Quillon: An idea for later

<<30>>
```

</details>

### Step 315: `Heraldo: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Big news
[  1 ] Heraldo: More news

<<30>>
```

</details>

### Step 316: `Heraldo: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Harnessimp: A change
[  1N] Harnessimp: Another change

<<30>>
```

</details>

### Step 317: `Harnessimp: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Quillon
[  1 ] Heraldo: Perusa

<<20>>
```

</details>

### Step 318: `Heraldo: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Quillon
[  1 ] Heraldo: Perusa

<<30>>
```

</details>

### Step 319: `Witnessa: note read 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witnessa

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: Perusa Witnessa
First line of the note.
Second line, with a tilde-here.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[  0] Quillon: Plans for the-weekend
Tue Nov 14 22:13:58 2023
To: witnessa
First line of the note.
Second line, with a tilde-here.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 319.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "A recipient's `note remove` persists." Stock note.c note_remove 395-416 changes the recipient list in memory only, and load_thread reads the old list back at the next boot, so Perusa sees the note again. @@
-To: Perusa Witnessa
+To: witnessa
```

### Step 320: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
You have 1 new note waiting.
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 321: `Perusa: idea read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  2] Quillon: An idea for later
Tue Nov 14 22:14:45 2023
To: all
A bridge.

<<20>>
```

</details>

### Step 322: `Quillon: note to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 323: `Quillon: note subject After the reboot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 324: `Quillon: note + Still posting.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 325: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 326: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 2 new notes waiting.

<<20>>
```

</details>

### Step 327: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 69, port 69.
RNG trace: 52420 draws in 13970 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 328: `Harnessimp: reboot`

Passes: stock 1 (closed), port 1 (closed) (ran 1).
Each server exited by itself: stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> Reboot by Harnessimp.
[connection closed]

```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Witnessa

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Clansa

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Heraldo

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

### Step 329: `restart`

Passes: stock 0, port 0 (ran 0).
RNG trace: 0 draws in 0 lines on both, the same.
Both servers booted again on the data the last run left, with epoch 1701296000 and seed 7.

No output.

### Step 330: `login Harnessimp`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Harnessimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (32 lines).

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
There are 2 new news articles waiting.
You have 3 unread ideas to peruse.

<<20>>
```

</details>

### Step 331: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 332: `Harnessimp: rngseed 170009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 333: `login Quillon`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Quillon: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Quillon has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (20 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Harnessimp the Swordpupil is here.
There are 2 new news articles waiting.
There are 2 changes waiting to be read.

<<20>>
```

</details>

### Step 334: `Quillon: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 335: `Quillon: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 336: `login Perusa`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Perusa: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (20 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Quillon the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<<20>>
```

</details>

### Step 337: `Perusa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 338: `Perusa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 339: `Harnessimp: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no notes for you.

<<20>>
```

</details>

### Step 340: `Harnessimp: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: An idea
[  1N] Quillon: A second idea
[  2N] Quillon: An idea for later

<<20>>
```

</details>

### Step 341: `Harnessimp: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 342: `Harnessimp: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Harnessimp: A change
[  1 ] Harnessimp: Another change

<<20>>
```

</details>

### Step 343: `Quillon: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no notes for you.

<<20>>
```

</details>

### Step 344: `Quillon: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: An idea
[  1 ] Quillon: A second idea
[  2 ] Quillon: An idea for later

<<20>>
```

</details>

### Step 345: `Quillon: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 346: `Quillon: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Harnessimp: A change
[  1N] Harnessimp: Another change

<<20>>
```

</details>

### Step 347: `Perusa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
There are no notes for you.

<<20>>
```

</details>

### Step 348: `Perusa: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (5 lines).

<details><summary>output</summary>

```text
[  0 ] Quillon: An idea
[  1 ] Quillon: A second idea
[  2 ] Quillon: An idea for later

<<20>>
```

</details>

### Step 349: `Perusa: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Big news
[  1 ] Heraldo: More news

<<20>>
```

</details>

### Step 350: `Perusa: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Harnessimp: A change
[  1 ] Harnessimp: Another change

<<20>>
```

</details>

### Step 351: `Harnessimp: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Quillon
[  1 ] Heraldo: Perusa

<<20>>
```

</details>

### Step 352: `Quillon: note to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 353: `Quillon: note subject Day fifteen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 354: `Quillon: note + A fresh note.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 355: `Quillon: note post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 356: `Quillon: idea to all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 357: `Quillon: idea subject A fresh idea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 358: `Quillon: idea + A tower of ivory.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 359: `Quillon: idea post`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Quillon

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 360: `Perusa: unread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
You have 1 new note waiting.
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.
RNG trace: 52388 draws in 13938 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 362: `Harnessimp: reboot`

Passes: stock 1 (closed), port 1 (closed) (ran 1).
Each server exited by itself: stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> Reboot by Harnessimp.
[connection closed]

```

</details>

#### Quillon

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

### Step 363: `restart`

Passes: stock 0, port 0 (ran 0).
RNG trace: 0 draws in 0 lines on both, the same.
Both servers booted again on the data the last run left, with epoch 1702505600 and seed 7.

No output.

### Step 364: `login Harnessimp`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Harnessimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (33 lines).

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
There are 2 new news articles waiting.
You have 1 new note waiting.
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 365: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 366: `Harnessimp: rngseed 170010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 170010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 367: `login Perusa`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Perusa: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Perusa has entered the game.

<<20>>
```

</details>

#### Perusa

Same on both (20 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Harnessimp the Swordpupil is here.
You have 1 new note waiting.
You have 1 unread idea to peruse.

<<20>>
```

</details>

### Step 368: `Perusa: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 369: `Perusa: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 370: `Harnessimp: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: Day fifteen

<<20>>
```

</details>

### Step 371: `Harnessimp: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: A fresh idea

<<20>>
```

</details>

### Step 372: `Harnessimp: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0N] Heraldo: Big news
[  1N] Heraldo: More news

<<20>>
```

</details>

### Step 373: `Harnessimp: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Harnessimp: A change
[  1 ] Harnessimp: Another change

<<20>>
```

</details>

### Step 374: `Perusa: note list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: Day fifteen

<<20>>
```

</details>

### Step 375: `Perusa: idea list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (3 lines).

<details><summary>output</summary>

```text
[  0N] Quillon: A fresh idea

<<20>>
```

</details>

### Step 376: `Perusa: news list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Big news
[  1 ] Heraldo: More news

<<20>>
```

</details>

### Step 377: `Perusa: changes list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Harnessimp: A change
[  1 ] Harnessimp: Another change

<<20>>
```

</details>

### Step 378: `Harnessimp: penalty list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
[  0 ] Heraldo: Quillon
[  1 ] Heraldo: Perusa

<<20>>
```

</details>

### Step 379: `Perusa: note read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0] Quillon: Day fifteen
Wed Nov 29 22:13:29 2023
To: all
A fresh note.

<<20>>
```

</details>

### Step 380: `Perusa: idea read`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Perusa

Same on both (6 lines).

<details><summary>output</summary>

```text
[  0] Quillon: A fresh idea
Wed Nov 29 22:13:30 2023
To: all
A tower of ivory.

<<20>>
```

</details>

### Step 381: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19, port 19.
RNG trace: 52370 draws in 13920 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 382: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 71 draws in 71 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
