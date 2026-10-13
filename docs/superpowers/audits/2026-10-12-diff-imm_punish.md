# Differential run: `imm_punish`

| | |
|---|---|
| Scenario | `imm_punish` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12, 14, 258 |
| Steps | 262, 413 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1700 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Lowgod | 13 / 13 |  | telnet |
| 9 | Lowgod: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Victim | 13 / 13 |  | telnet |
| 11 | Victim: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Bystander | 13 / 13 |  | telnet |
| 13 | Bystander: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | login Denied | 13 / 13 |  | telnet |
| 15 | Denied: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 70 / 70 | same |
| 18 | Harnessimp: rngseed 1701 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: advance | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: advance victim | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: advance victim abc | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: advance nosuchone 5 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: advance monster 5 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: advance victim 0 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: advance victim 61 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: advance victim 5 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: advance victim 3 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: advance victim 3 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: advance lowgod 55 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: trust | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: trust victim | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: trust victim abc | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: trust nosuchone 5 | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: trust victim -1 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: trust victim 61 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: trust victim 10 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Victim: score | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: trust victim 0 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Lowgod: advance victim 10 | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Lowgod: advance victim 56 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Lowgod: trust victim 56 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Victim: score | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Lowgod: score | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 760 / 760 | same |
| 45 | Harnessimp: rngseed 1702 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: restore | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: restore all | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: restore victim | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: restore monster | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: restore nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Lowgod: restore all | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 260 / 260 | same |
| 54 | Harnessimp: rngseed 1703 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: freeze | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: freeze nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: freeze monster | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: freeze harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: freeze victim | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Victim: look | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Victim: say I am frozen. | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: freeze victim | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Victim: say I am thawed. | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Lowgod: freeze harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: wiznet secure | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: log | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: log nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: log monster | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: log victim | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Victim: say A logged line. | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: log victim | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Victim: say An unlogged line. | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: log all | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Bystander: say Everyone is logged. | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: log all | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Bystander: say Nobody is logged. | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: wiznet off | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: noemote | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: noemote nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: noemote monster | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: noemote harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Lowgod: noemote harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: noemote victim | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: noshout | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: noshout nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: noshout monster | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: noshout harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Lowgod: noshout harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: noshout victim | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: notell | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: notell nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: notell monster | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: notell harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Lowgod: notell harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: notell victim | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: nochannels | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: nochannels nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: nochannels monster | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: nochannels harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Lowgod: nochannels harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: nochannels victim | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Victim: emote tries to emote. | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Victim: tell bystander Muted? | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Victim: gossip Muted? | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Victim: channels | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: noemote victim | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: noshout victim | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: notell victim | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: nochannels victim | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Victim: emote emotes again. | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1572 / 1572 | same |
| 113 | Harnessimp: rngseed 1704 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: flag char victim plr killer thief | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Victim: who | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: pardon | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: pardon victim | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: pardon nosuchone killer | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: pardon monster killer | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: pardon victim bogus | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: pardon victim killer | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: pardon victim killer | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: pardon victim thief | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: pardon victim thief | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Victim: who | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 266 / 266 | same |
| 127 | Harnessimp: rngseed 1705 | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: snoop | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: snoop nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: snoop monster | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: snoop harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: snoop victim | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Victim: look | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Victim: say I am being watched. | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Bystander: say Hello, Victim. | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Lowgod: snoop victim | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Lowgod: snoop harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Lowgod: snoop bystander | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Bystander: say Watched too. | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: snoop lowgod | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Lowgod: snoop lowgod | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: snoop harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Victim: say Nobody watches now. | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: protect | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: protect nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: protect victim | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: snoop victim | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: protect victim | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: snoop victim | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: snoop harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: advance bystander 55 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: trust lowgod 57 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Lowgod: snoop bystander | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: trust lowgod 50 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Bystander: snoop lowgod | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: trust lowgod 0 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Lowgod: snoop lowgod | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: advance bystander 1 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 768 / 768 | same |
| 160 | Harnessimp: rngseed 1706 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: force | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: force victim | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: force victim delete | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: force nosuchone look | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: force harnessimp look | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: force victim say Forced to say this. | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: force monster say A forced monster. | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: force all say Everyone says this. | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: force players say Players say this. | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: force gods say Gods say this. | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: force lowgod say A forced god. | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Lowgod: force harnessimp look | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Lowgod: force victim look | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Lowgod: force monster say Forced by a lower god. | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Lowgod: force all look | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Lowgod: force players look | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: transfer victim 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: transfer bystander 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Lowgod: snoop victim | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Lowgod: force victim look | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Lowgod: force monster look | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: force victim say The imp reaches in. | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: transfer victim | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: transfer bystander | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 308 / 308 | same |
| 186 | Harnessimp: rngseed 1707 | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: transfer | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: transfer nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: transfer victim 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: transfer victim | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: transfer victim 99999 | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: transfer victim nosuchplace | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: transfer monster 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: at 3001 transfer monster | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: transfer monster | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: teleport bystander 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: transfer all 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: transfer all | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: transfer harnessimp 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 592 / 592 | same |
| 201 | Harnessimp: rngseed 1708 | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Victim: kill monster | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Victim: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 206 | Victim: look | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: load mob 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: stat mob aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Victim: kill monster | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: transfer victim 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Victim: wait_out | 12 (prompt) / 12 (prompt) |  | same |
| 214 | Victim: look | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: transfer victim | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: purge aggressive | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: restore room | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 203 / 203 | same |
| 219 | Harnessimp: rngseed 1709 | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: sla monster | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: slay | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: slay nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: slay harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: slay monster | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Lowgod: slay harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: slay bystander | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Bystander: look | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: slay lowgod | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Lowgod: look | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: restore all | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9 / 9 | same |
| 233 | Harnessimp: rngseed 1710 | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: deny | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: deny nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: deny monster | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: deny harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: deny denied | 1 (prompt) / 1 (prompt) |  | same |
| 239 | step 2 | 2 / 2 |  | same |
| 240 | Lowgod: deny harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: disconnect | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: disconnect nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: disconnect 9999 | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: disconnect monster | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: disconnect bystander | 1 (prompt) / 1 (prompt) |  | same |
| 246 | step 2 | 2 / 2 |  | same |
| 247 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: snoop bystander | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: disconnect bystander | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: sockets bystander | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: force bystander say Said with no link. | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: pecho bystander Anyone there? | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: transfer bystander 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: transfer bystander | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: freeze bystander | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: freeze bystander | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: restore bystander | 1 (prompt) / 1 (prompt) |  | same |
| 258 | login Bystander | 4 / 4 |  | telnet |
| 259 | Bystander: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Bystander: look | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 946 / 946 | same |
| 262 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 1700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1700.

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

### Step 10: `login Victim`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Victim: stock WILL ECHO after 'Give me a password for Victim: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Victim: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim has entered the game.

<<20>>
```

</details>

#### Victim

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Victim (Y/N)? New character.
Give me a password for Victim:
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

### Step 11: `Victim: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Bystander`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Bystander: stock WILL ECHO after 'Give me a password for Bystander: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Bystander: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander has entered the game.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander has entered the game.

<<20>>
```

</details>

#### Bystander

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Bystander (Y/N)? New character.
Give me a password for Bystander:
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
Victim the Swordpupil is here.
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Bystander: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bystander

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `login Denied`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Denied: stock WILL ECHO after 'Give me a password for Denied: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Denied: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Denied has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Denied has entered the game.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Denied has entered the game.

<<20>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Denied has entered the game.

<<20>>
```

</details>

#### Denied

Same on both (48 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Denied (Y/N)? New character.
Give me a password for Denied:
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
Bystander the Swordpupil is here.
Victim the Swordpupil is here.
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 15: `Denied: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Denied

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 16: `Harnessimp: load mob 3702`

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

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 17: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 70, port 70.
RNG trace: 70 draws in 73 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 18: `Harnessimp: rngseed 1701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1701.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 19: `Harnessimp: advance`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: advance <char> <level>.

<<20>>
```

</details>

### Step 20: `Harnessimp: advance victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: advance <char> <level>.

<<20>>
```

</details>

### Step 21: `Harnessimp: advance victim abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: advance <char> <level>.

<<20>>
```

</details>

### Step 22: `Harnessimp: advance nosuchone 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That player is not here.

<<20>>
```

</details>

### Step 23: `Harnessimp: advance monster 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 24: `Harnessimp: advance victim 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level must be 1 to 60.

<<20>>
```

</details>

### Step 25: `Harnessimp: advance victim 61`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level must be 1 to 60.

<<20>>
```

</details>

### Step 26: `Harnessimp: advance victim 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 5.

<<20>>
```

</details>

### Step 27: `Harnessimp: advance victim 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Lowering a player's level!

<<20>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  NNNNOOOO ****
You are now level 3.

<<10>>
```

</details>

### Step 28: `Harnessimp: advance victim 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Lowering a player's level!

<<20>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  NNNNOOOO ****
You are now level 3.

<<10>>
```

</details>

### Step 29: `Harnessimp: advance lowgod 55`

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
You are now level 55.

<<20>>
```

</details>

### Step 30: `Harnessimp: trust`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: trust <char> <level>.

<<20>>
```

</details>

### Step 31: `Harnessimp: trust victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: trust <char> <level>.

<<20>>
```

</details>

### Step 32: `Harnessimp: trust victim abc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: trust <char> <level>.

<<20>>
```

</details>

### Step 33: `Harnessimp: trust nosuchone 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That player is not here.

<<20>>
```

</details>

### Step 34: `Harnessimp: trust victim -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level must be 0 (reset) or 1 to 60.

<<20>>
```

</details>

### Step 35: `Harnessimp: trust victim 61`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Level must be 0 (reset) or 1 to 60.

<<20>>
```

</details>

### Step 36: `Harnessimp: trust victim 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Victim: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Victim the Sentry, level 3, 17 years old (0 hours).
You are trusted at level 10.
Race: human  Sex: male  Class: warrior
You have 10/38 hit, 100/106 mana, 100/118 movement.
You have 13 practices and 13 training sessions.
You are carrying 5/48 items with weight 14/172 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 3000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are neutral.

<<10>>
```

</details>

### Step 38: `Harnessimp: trust victim 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 39: `Lowgod: advance victim 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 40: `Lowgod: advance victim 56`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 41: `Lowgod: trust victim 56`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 42: `Victim: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Victim the Sentry, level 3, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 10/38 hit, 100/106 mana, 100/118 movement.
You have 13 practices and 13 training sessions.
You are carrying 5/48 items with weight 14/172 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 3000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are neutral.

<<10>>
```

</details>

### Step 43: `Lowgod: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Lowgod the Immortal Warlord, level 55, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/624 hit, 100/208 mana, 100/424 movement.
You have 59 practices and 57 training sessions.
You are carrying 5/1000 items with weight 14/1000000 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 55000 exp, and have 0 gold and 0 silver coins.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Holy Light: off
Hitroll: 2  Damroll: 2.
Alignment: 0.  You are neutral.

<<20>>
```

</details>

### Step 44: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 760, port 760.
RNG trace: 760 draws in 605 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 45: `Harnessimp: rngseed 1702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1702.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Harnessimp: restore`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 47: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 48: `Harnessimp: restore all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
All active players restored.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 49: `Harnessimp: restore victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<38>>
```

</details>

### Step 50: `Harnessimp: restore monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 51: `Harnessimp: restore nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 52: `Lowgod: restore all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<624>>
```

</details>

### Step 53: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 260, port 260.
RNG trace: 260 draws in 216 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 54: `Harnessimp: rngseed 1703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1703.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 55: `Harnessimp: freeze`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Freeze whom?

<<20>>
```

</details>

### Step 56: `Harnessimp: freeze nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 57: `Harnessimp: freeze monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 58: `Harnessimp: freeze harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 59: `Harnessimp: freeze victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
FREEZE set.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't do ANYthing!

<<38>>
```

</details>

### Step 60: `Victim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You're totally frozen!

<<38>>
```

</details>

### Step 61: `Victim: say I am frozen.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You're totally frozen!

<<38>>
```

</details>

### Step 62: `Harnessimp: freeze victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
FREEZE removed.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can play again.

<<38>>
```

</details>

### Step 63: `Victim: say I am thawed.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim says 'I am thawed.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'I am thawed.'

<<624>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I am thawed.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'I am thawed.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'I am thawed.'

<<20>>
```

</details>

### Step 64: `Lowgod: freeze harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<624>>
```

</details>

### Step 65: `Harnessimp: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 66: `Harnessimp: wiznet secure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see secure on wiznet.

<<20>>
```

</details>

### Step 67: `Harnessimp: log`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Log whom?

<<20>>
```

</details>

### Step 68: `Harnessimp: log nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 69: `Harnessimp: log monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 70: `Harnessimp: log victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
LOG set.

<<20>>
```

</details>

### Step 71: `Victim: say A logged line.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Log Victim: say A logged line.
Victim says 'A logged line.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'A logged line.'

<<624>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'A logged line.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'A logged line.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'A logged line.'

<<20>>
```

</details>

### Step 72: `Harnessimp: log victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
LOG removed.

<<20>>
```

</details>

### Step 73: `Victim: say An unlogged line.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim says 'An unlogged line.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'An unlogged line.'

<<624>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'An unlogged line.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'An unlogged line.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'An unlogged line.'

<<20>>
```

</details>

### Step 74: `Harnessimp: log all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Log ALL on.

<<20>>
```

</details>

### Step 75: `Bystander: say Everyone is logged.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Log Bystander: say Everyone is logged.
Bystander says 'Everyone is logged.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Everyone is logged.'

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Everyone is logged.'

<<38>>
```

</details>

#### Bystander

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Everyone is logged.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Everyone is logged.'

<<20>>
```

</details>

### Step 76: `Harnessimp: log all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Log ALL off.

<<20>>
```

</details>

### Step 77: `Bystander: say Nobody is logged.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Bystander says 'Nobody is logged.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Nobody is logged.'

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Nobody is logged.'

<<38>>
```

</details>

#### Bystander

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Nobody is logged.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Nobody is logged.'

<<20>>
```

</details>

### Step 78: `Harnessimp: wiznet off`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Signing off of Wiznet.

<<20>>
```

</details>

### Step 79: `Harnessimp: noemote`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Noemote whom?

<<20>>
```

</details>

### Step 80: `Harnessimp: noemote nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 81: `Harnessimp: noemote monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOEMOTE set.

<<20>>
```

</details>

### Step 82: `Harnessimp: noemote harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 83: `Lowgod: noemote harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<624>>
```

</details>

### Step 84: `Harnessimp: noemote victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOEMOTE set.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't emote!

<<38>>
```

</details>

### Step 85: `Harnessimp: noshout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Noshout whom?

<<20>>
```

</details>

### Step 86: `Harnessimp: noshout nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 87: `Harnessimp: noshout monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 88: `Harnessimp: noshout harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 89: `Lowgod: noshout harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<624>>
```

</details>

### Step 90: `Harnessimp: noshout victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOSHOUT set.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't shout!

<<38>>
```

</details>

### Step 91: `Harnessimp: notell`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
Notell whom?
<<20>>
```

</details>

### Step 92: `Harnessimp: notell nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 93: `Harnessimp: notell monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOTELL removed.

<<20>>
```

</details>

### Step 94: `Harnessimp: notell harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 95: `Lowgod: notell harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<624>>
```

</details>

### Step 96: `Harnessimp: notell victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOTELL set.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't tell!

<<38>>
```

</details>

### Step 97: `Harnessimp: nochannels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
Nochannel whom?
<<20>>
```

</details>

### Step 98: `Harnessimp: nochannels nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 99: `Harnessimp: nochannels monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOCHANNELS removed.

<<20>>
```

</details>

### Step 100: `Harnessimp: nochannels harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 101: `Lowgod: nochannels harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<624>>
```

</details>

### Step 102: `Harnessimp: nochannels victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOCHANNELS set.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The gods have revoked your channel priviliges.

<<38>>
```

</details>

### Step 103: `Victim: emote tries to emote.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't show your emotions.

<<38>>
```

</details>

### Step 104: `Victim: tell bystander Muted?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
Your message didn't get through.

<<38>>
```

</details>

### Step 105: `Victim: gossip Muted?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
The gods have revoked your channel priviliges.

<<38>>
```

</details>

### Step 106: `Victim: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (18 lines).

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
You cannot use tell.
You cannot use channels.
You cannot show emotions.

<<38>>
```

</details>

### Step 107: `Harnessimp: noemote victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOEMOTE removed.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can emote again.

<<38>>
```

</details>

### Step 108: `Harnessimp: noshout victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOSHOUT removed.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can shout again.

<<38>>
```

</details>

### Step 109: `Harnessimp: notell victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOTELL removed.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You can tell again.

<<38>>
```

</details>

### Step 110: `Harnessimp: nochannels victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
NOCHANNELS removed.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The gods have restored your channel priviliges.

<<38>>
```

</details>

### Step 111: `Victim: emote emotes again.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim emotes again.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim emotes again.

<<624>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim emotes again.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim emotes again.

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim emotes again.

<<20>>
```

</details>

### Step 112: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1572, port 1572.
RNG trace: 1588 draws in 1259 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 113: `Harnessimp: rngseed 1704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1704.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 114: `Harnessimp: flag char victim plr killer thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 115: `Victim: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (9 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Denied the Swordpupil
[ 1  Human War] Bystander the Swordpupil
[ 3  Human War] (KILLER) (THIEF) Victim the Sentry
[55  Human IMM] Lowgod the Immortal Warlord
[60  Human IMP] Harnessimp the Swordpupil

Players found: 5

<<38>>
```

</details>

### Step 116: `Harnessimp: pardon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: pardon <character> <killer|thief>.

<<20>>
```

</details>

### Step 117: `Harnessimp: pardon victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: pardon <character> <killer|thief>.

<<20>>
```

</details>

### Step 118: `Harnessimp: pardon nosuchone killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 119: `Harnessimp: pardon monster killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 120: `Harnessimp: pardon victim bogus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Syntax: pardon <character> <killer|thief>.

<<20>>
```

</details>

### Step 121: `Harnessimp: pardon victim killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Killer flag removed.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You are no longer a KILLER.

<<38>>
```

</details>

### Step 122: `Harnessimp: pardon victim killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 123: `Harnessimp: pardon victim thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Thief flag removed.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You are no longer a THIEF.

<<38>>
```

</details>

### Step 124: `Harnessimp: pardon victim thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 125: `Victim: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (9 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Denied the Swordpupil
[ 1  Human War] Bystander the Swordpupil
[ 3  Human War] Victim the Sentry
[55  Human IMM] Lowgod the Immortal Warlord
[60  Human IMP] Harnessimp the Swordpupil

Players found: 5

<<38>>
```

</details>

### Step 126: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 266, port 266.
RNG trace: 266 draws in 198 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 127: `Harnessimp: rngseed 1705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1705.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 128: `Harnessimp: snoop`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Snoop whom?

<<20>>
```

</details>

### Step 129: `Harnessimp: snoop nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 130: `Harnessimp: snoop monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No descriptor to snoop.

<<20>>
```

</details>

### Step 131: `Harnessimp: snoop harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Cancelling all snoops.

<<20>>
```

</details>

### Step 132: `Harnessimp: snoop victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 133: `Victim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
% look
Victim> Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
There is a monster leashed here.
Denied the Swordpupil is here.
Bystander the Swordpupil is here.
Lowgod the Immortal Warlord is here.
Harnessimp the Swordpupil is here.

<<38>>
<<20>>
```

</details>

#### Victim

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
There is a monster leashed here.
Denied the Swordpupil is here.
Bystander the Swordpupil is here.
Lowgod the Immortal Warlord is here.
Harnessimp the Swordpupil is here.

<<38>>
```

</details>

### Step 134: `Victim: say I am being watched.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

% say I am being watched.
Victim says 'I am being watched.'
Victim> You say 'I am being watched.'

<<38>>
<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'I am being watched.'

<<624>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I am being watched.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'I am being watched.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'I am being watched.'

<<20>>
```

</details>

### Step 135: `Bystander: say Hello, Victim.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Bystander says 'Hello, Victim.'
Victim> Bystander says 'Hello, Victim.'

<<38>>
<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Hello, Victim.'

<<624>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
Bystander says 'Hello, Victim.'

<<38>>
```

</details>

#### Bystander

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Hello, Victim.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Hello, Victim.'

<<20>>
```

</details>

### Step 136: `Lowgod: snoop victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Busy already.

<<624>>
```

</details>

### Step 137: `Lowgod: snoop harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<624>>
```

</details>

### Step 138: `Lowgod: snoop bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<624>>
```

</details>

### Step 139: `Bystander: say Watched too.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Bystander says 'Watched too.'
Victim>
Bystander says 'Watched too.'

<<38>>
<<20>>
```

</details>

#### Lowgod

Same on both (6 lines).

<details><summary>output</summary>

```text
% say Watched too.
Bystander says 'Watched too.'
Bystander> You say 'Watched too.'

<<20>>
<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Watched too.'

<<38>>
```

</details>

#### Bystander

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Watched too.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander says 'Watched too.'

<<20>>
```

</details>

### Step 140: `Harnessimp: snoop lowgod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 141: `Lowgod: snoop lowgod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
% snoop lowgod
Lowgod> Cancelling all snoops.

<<624>>
<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Cancelling all snoops.

<<624>>
```

</details>

### Step 142: `Harnessimp: snoop harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Cancelling all snoops.

<<20>>
```

</details>

### Step 143: `Victim: say Nobody watches now.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim says 'Nobody watches now.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'Nobody watches now.'

<<624>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Nobody watches now.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'Nobody watches now.'

<<20>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'Nobody watches now.'

<<20>>
```

</details>

### Step 144: `Harnessimp: protect`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Protect whom from snooping?

<<20>>
```

</details>

### Step 145: `Harnessimp: protect nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find them.

<<20>>
```

</details>

### Step 146: `Harnessimp: protect victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim is now snoop-proof.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

You are now immune to snooping.

<<38>>
```

</details>

### Step 147: `Harnessimp: snoop victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 148: `Harnessimp: protect victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim is no longer snoop-proof.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Your snoop-proofing was just removed.

<<38>>
```

</details>

### Step 149: `Harnessimp: snoop victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 150: `Harnessimp: snoop harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Cancelling all snoops.

<<20>>
```

</details>

### Step 151: `Harnessimp: advance bystander 55`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Bystander

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 55.

<<20>>
```

</details>

### Step 152: `Harnessimp: trust lowgod 57`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Lowgod: snoop bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<624>>
```

</details>

### Step 154: `Harnessimp: trust lowgod 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 155: `Bystander: snoop lowgod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (6 lines).

<details><summary>output</summary>

```text

% snoop lowgod
Bystander> No snoop loops.

<<20>>
<<624>>
```

</details>

#### Bystander

Same on both (3 lines).

<details><summary>output</summary>

```text
No snoop loops.

<<20>>
```

</details>

### Step 156: `Harnessimp: trust lowgod 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 157: `Lowgod: snoop lowgod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Cancelling all snoops.

<<624>>
```

</details>

### Step 158: `Harnessimp: advance bystander 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Lowering a player's level!

<<20>>
```

</details>

#### Bystander

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  NNNNOOOO ****
You are now level 1.

<<10>>
```

</details>

### Step 159: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 768, port 768.
RNG trace: 768 draws in 597 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 160: `Harnessimp: rngseed 1706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1706.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Harnessimp: force`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Force whom to do what?

<<20>>
```

</details>

### Step 162: `Harnessimp: force victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Force whom to do what?

<<20>>
```

</details>

### Step 163: `Harnessimp: force victim delete`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That will NOT be done.

<<20>>
```

</details>

### Step 164: `Harnessimp: force nosuchone look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 165: `Harnessimp: force harnessimp look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Aye aye, right away!

<<20>>
```

</details>

### Step 166: `Harnessimp: force victim say Forced to say this.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim says 'Forced to say this.'
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'Forced to say this.'

<<624>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say Forced to say this.'.
You say 'Forced to say this.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'Forced to say this.'

<<10>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'Forced to say this.'

<<20>>
```

</details>

### Step 167: `Harnessimp: force monster say A forced monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The monster says 'A forced monster.'
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'A forced monster.'

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'A forced monster.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'A forced monster.'

<<10>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'A forced monster.'

<<20>>
```

</details>

### Step 168: `Harnessimp: force all say Everyone says this.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Denied says 'Everyone says this.'
Bystander says 'Everyone says this.'
Victim says 'Everyone says this.'
Lowgod says 'Everyone says this.'
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (8 lines).

<details><summary>output</summary>

```text

Denied says 'Everyone says this.'
Bystander says 'Everyone says this.'
Victim says 'Everyone says this.'
Harnessimp forces you to 'say Everyone says this.'.
You say 'Everyone says this.'

<<624>>
```

</details>

#### Victim

Same on both (8 lines).

<details><summary>output</summary>

```text

Denied says 'Everyone says this.'
Bystander says 'Everyone says this.'
Harnessimp forces you to 'say Everyone says this.'.
You say 'Everyone says this.'
Lowgod says 'Everyone says this.'

<<38>>
```

</details>

#### Bystander

Same on both (8 lines).

<details><summary>output</summary>

```text

Denied says 'Everyone says this.'
Harnessimp forces you to 'say Everyone says this.'.
You say 'Everyone says this.'
Victim says 'Everyone says this.'
Lowgod says 'Everyone says this.'

<<10>>
```

</details>

#### Denied

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say Everyone says this.'.
You say 'Everyone says this.'
Bystander says 'Everyone says this.'
Victim says 'Everyone says this.'
Lowgod says 'Everyone says this.'

<<20>>
```

</details>

### Step 169: `Harnessimp: force players say Players say this.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Denied says 'Players say this.'
Bystander says 'Players say this.'
Victim says 'Players say this.'
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (6 lines).

<details><summary>output</summary>

```text

Denied says 'Players say this.'
Bystander says 'Players say this.'
Victim says 'Players say this.'

<<624>>
```

</details>

#### Victim

Same on both (7 lines).

<details><summary>output</summary>

```text

Denied says 'Players say this.'
Bystander says 'Players say this.'
Harnessimp forces you to 'say Players say this.'.
You say 'Players say this.'

<<38>>
```

</details>

#### Bystander

Same on both (7 lines).

<details><summary>output</summary>

```text

Denied says 'Players say this.'
Harnessimp forces you to 'say Players say this.'.
You say 'Players say this.'
Victim says 'Players say this.'

<<10>>
```

</details>

#### Denied

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say Players say this.'.
You say 'Players say this.'
Bystander says 'Players say this.'
Victim says 'Players say this.'

<<20>>
```

</details>

### Step 170: `Harnessimp: force gods say Gods say this.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Lowgod says 'Gods say this.'
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say Gods say this.'.
You say 'Gods say this.'

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod says 'Gods say this.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod says 'Gods say this.'

<<10>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod says 'Gods say this.'

<<20>>
```

</details>

### Step 171: `Harnessimp: force lowgod say A forced god.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Lowgod says 'A forced god.'
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say A forced god.'.
You say 'A forced god.'

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod says 'A forced god.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod says 'A forced god.'

<<10>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod says 'A forced god.'

<<20>>
```

</details>

### Step 172: `Lowgod: force harnessimp look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Do it yourself!

<<624>>
```

</details>

### Step 173: `Lowgod: force victim look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Not at your level!

<<624>>
```

</details>

### Step 174: `Lowgod: force monster say Forced by a lower god.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'Forced by a lower god.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text
The monster says 'Forced by a lower god.'
Ok.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'Forced by a lower god.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'Forced by a lower god.'

<<10>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'Forced by a lower god.'

<<20>>
```

</details>

### Step 175: `Lowgod: force all look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Not at your level!

<<624>>
```

</details>

### Step 176: `Lowgod: force players look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Not at your level!

<<624>>
```

</details>

### Step 177: `Harnessimp: transfer victim 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<624>>
```

</details>

#### Victim

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 178: `Harnessimp: transfer bystander 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Bystander disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander disappears in a mushroom cloud.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander arrives from a puff of smoke.

<<38>>
```

</details>

#### Bystander

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Victim the Sentry is here.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 179: `Lowgod: snoop victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
That character is in a private room.

<<624>>
```

</details>

### Step 180: `Lowgod: force victim look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
That character is in a private room.

<<624>>
```

</details>

### Step 181: `Lowgod: force monster look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<624>>
```

</details>

### Step 182: `Harnessimp: force victim say The imp reaches in.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'say The imp reaches in.'.
You say 'The imp reaches in.'

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim says 'The imp reaches in.'

<<13>>
```

</details>

### Step 183: `Harnessimp: transfer victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<624>>
```

</details>

#### Victim

Same on both (14 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
There is a monster leashed here.
Denied the Swordpupil is here.
Lowgod the Immortal Warlord is here.
Harnessimp the Swordpupil is here.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<20>>
```

</details>

### Step 184: `Harnessimp: transfer bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Bystander arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander arrives from a puff of smoke.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander arrives from a puff of smoke.

<<38>>
```

</details>

#### Bystander

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Victim the Sentry is here.
There is a monster leashed here.
Denied the Swordpupil is here.
Lowgod the Immortal Warlord is here.
Harnessimp the Swordpupil is here.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander arrives from a puff of smoke.

<<20>>
```

</details>

### Step 185: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 308, port 308.
RNG trace: 308 draws in 241 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 186: `Harnessimp: rngseed 1707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1707.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 187: `Harnessimp: transfer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Transfer whom (and where)?

<<20>>
```

</details>

### Step 188: `Harnessimp: transfer nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 189: `Harnessimp: transfer victim 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<624>>
```

</details>

#### Victim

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

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 190: `Harnessimp: transfer victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<624>>
```

</details>

#### Victim

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Bystander the Swordpupil is here.
There is a monster leashed here.
Denied the Swordpupil is here.
Lowgod the Immortal Warlord is here.
Harnessimp the Swordpupil is here.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<20>>
```

</details>

### Step 191: `Harnessimp: transfer victim 99999`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 192: `Harnessimp: transfer victim nosuchplace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 193: `Harnessimp: transfer monster 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The monster disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster disappears in a mushroom cloud.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster disappears in a mushroom cloud.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster disappears in a mushroom cloud.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 194: `Harnessimp: at 3001 transfer monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The monster disappears in a mushroom cloud.
The monster arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 195: `Harnessimp: transfer monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The monster arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster arrives from a puff of smoke.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster arrives from a puff of smoke.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster arrives from a puff of smoke.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster arrives from a puff of smoke.

<<20>>
```

</details>

### Step 196: `Harnessimp: teleport bystander 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Bystander disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander disappears in a mushroom cloud.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander disappears in a mushroom cloud.

<<38>>
```

</details>

#### Bystander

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

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 197: `Harnessimp: transfer all 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Denied disappears in a mushroom cloud.
Ok.
Ok.
Victim disappears in a mushroom cloud.
Ok.
Lowgod disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (19 lines).

<details><summary>output</summary>

```text

Denied disappears in a mushroom cloud.
Victim disappears in a mushroom cloud.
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
Victim the Sentry is here.
Bystander the Swordpupil is here.
Denied the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<624>>
```

</details>

#### Victim

Same on both (18 lines).

<details><summary>output</summary>

```text

Denied disappears in a mushroom cloud.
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
Bystander the Swordpupil is here.
Denied the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Lowgod arrives from a puff of smoke.

<<38>>
```

</details>

#### Bystander

Same on both (18 lines).

<details><summary>output</summary>

```text

Denied arrives from a puff of smoke.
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
Denied the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Victim arrives from a puff of smoke.
Lowgod arrives from a puff of smoke.

<<13>>
```

</details>

#### Denied

Same on both (19 lines).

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
Bystander the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Bystander disappears in a mushroom cloud.
Bystander arrives from a puff of smoke.
Victim arrives from a puff of smoke.
Lowgod arrives from a puff of smoke.

<<20>>
```

</details>

### Step 198: `Harnessimp: transfer all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Denied arrives from a puff of smoke.
Ok.
Bystander arrives from a puff of smoke.
Ok.
Victim arrives from a puff of smoke.
Ok.
Lowgod arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (18 lines).

<details><summary>output</summary>

```text

Denied disappears in a mushroom cloud.
Bystander disappears in a mushroom cloud.
Victim disappears in a mushroom cloud.
Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Victim the Sentry is here.
Bystander the Swordpupil is here.
Denied the Swordpupil is here.
There is a monster leashed here.
Harnessimp the Swordpupil is here.

<<624>>
```

</details>

#### Victim

Same on both (17 lines).

<details><summary>output</summary>

```text

Denied disappears in a mushroom cloud.
Bystander disappears in a mushroom cloud.
Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Bystander the Swordpupil is here.
Denied the Swordpupil is here.
There is a monster leashed here.
Harnessimp the Swordpupil is here.
Lowgod arrives from a puff of smoke.

<<38>>
```

</details>

#### Bystander

Same on both (16 lines).

<details><summary>output</summary>

```text

Denied disappears in a mushroom cloud.
Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Denied the Swordpupil is here.
There is a monster leashed here.
Harnessimp the Swordpupil is here.
Victim arrives from a puff of smoke.
Lowgod arrives from a puff of smoke.

<<13>>
```

</details>

#### Denied

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
There is a monster leashed here.
Harnessimp the Swordpupil is here.
Bystander arrives from a puff of smoke.
Victim arrives from a puff of smoke.
Lowgod arrives from a puff of smoke.

<<20>>
```

</details>

### Step 199: `Harnessimp: transfer harnessimp 3700`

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
Lowgod the Immortal Warlord is here.
Victim the Sentry is here.
Bystander the Swordpupil is here.
Denied the Swordpupil is here.
There is a monster leashed here.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp disappears in a mushroom cloud.
Harnessimp arrives from a puff of smoke.

<<624>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp disappears in a mushroom cloud.
Harnessimp arrives from a puff of smoke.

<<38>>
```

</details>

#### Bystander

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp disappears in a mushroom cloud.
Harnessimp arrives from a puff of smoke.

<<13>>
```

</details>

#### Denied

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp disappears in a mushroom cloud.
Harnessimp arrives from a puff of smoke.

<<20>>
```

</details>

### Step 200: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 592, port 592.
RNG trace: 592 draws in 470 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 201: `Harnessimp: rngseed 1708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1708.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 202: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 203: `Victim: kill monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim's slash misses the monster.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim's slash misses the monster.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash misses the monster.
The monster is in excellent condition.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim's slash misses the monster.

<<13>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim's slash misses the monster.

<<20>>
```

</details>

### Step 204: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 205: `Victim: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<38>>
```

</details>

### Step 206: `Victim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.
Lowgod the Immortal Warlord is here.
Bystander the Swordpupil is here.
Denied the Swordpupil is here.
There is a monster leashed here.

<<38>>
```

</details>

### Step 207: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 208: `Harnessimp: load mob 3704`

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

Harnessimp has created the aggressive monster!

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the aggressive monster!

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the aggressive monster!

<<19>>
```

</details>

#### Denied

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has created the aggressive monster!
You block the aggressive monster's attack with your shield.
The aggressive monster is in excellent condition.

<<20>>
```

</details>

### Step 209: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 210: `Harnessimp: stat mob aggressive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: monster aggressive
Vnum: 3704  Format: new  Race: school monster  Group: 0  Sex: none  Room: 3700
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 8/8  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 0  Gold: 0  Silver: 11  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  claw
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: disarm parry
Immune: summon charm
Vulnerable: magic
Form: edible biped mammal
Parts: head arms legs heart brains guts feet ears eyes tail claws
Master: (none)  Leader: (none)  Pet: (none)
Short description: the aggressive monster
Long  description: There is an aggressive monster leashed here.

<<20>>
```

</details>

### Step 211: `Victim: kill monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim's slash scratches the aggressive monster.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim's slash scratches the aggressive monster.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash scratches the aggressive monster.
The aggressive monster has quite a few wounds.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim's slash scratches the aggressive monster.

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim's slash scratches the aggressive monster.

<<20>>
```

</details>

### Step 212: `Harnessimp: transfer victim 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<624>>
```

</details>

#### Victim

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

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 213: `Victim: wait_out`

Passes: stock 12 (prompt), port 12 (prompt) (ran 12).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<38>>
```

</details>

### Step 214: `Victim: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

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

<<38>>
```

</details>

### Step 215: `Harnessimp: transfer victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<624>>
```

</details>

#### Victim

Same on both (16 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
There is an aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Lowgod the Immortal Warlord is here.
Bystander the Swordpupil is here.
Denied the Swordpupil is here.
There is a monster leashed here.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<20>>
```

</details>

### Step 216: `Harnessimp: purge aggressive`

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

Harnessimp purges the aggressive monster.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the aggressive monster.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the aggressive monster.

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the aggressive monster.

<<20>>
```

</details>

### Step 217: `Harnessimp: restore room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Room restored.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 218: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 203, port 203.
RNG trace: 296 draws in 260 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 219: `Harnessimp: rngseed 1709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1709.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Harnessimp: sla monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
If you want to SLAY, spell it out.

<<20>>
```

</details>

### Step 221: `Harnessimp: slay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Slay whom?

<<20>>
```

</details>

### Step 222: `Harnessimp: slay nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 223: `Harnessimp: slay harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Suicide is a mortal sin.

<<20>>
```

</details>

### Step 224: `Harnessimp: slay monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You slay it in cold blood!
The monster's arm is sliced from its dead body.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays the monster in cold blood!
The monster's arm is sliced from its dead body.

<<624>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays the monster in cold blood!
The monster's arm is sliced from its dead body.

<<38>>
```

</details>

#### Bystander

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays the monster in cold blood!
The monster's arm is sliced from its dead body.

<<19>>
```

</details>

#### Denied

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays the monster in cold blood!
The monster's arm is sliced from its dead body.

<<20>>
```

</details>

### Step 225: `Harnessimp: load mob 3702`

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

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 226: `Lowgod: slay harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<624>>
```

</details>

### Step 227: `Harnessimp: slay bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You slay him in cold blood!
Bystander's head is shattered, and his brains splash all over you.

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays Bystander in cold blood!
Bystander's head is shattered, and his brains splash all over you.

<<624>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays Bystander in cold blood!
Bystander's head is shattered, and his brains splash all over you.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slays you in cold blood!

<<19>>
```

</details>

#### Denied

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays Bystander in cold blood!
Bystander's head is shattered, and his brains splash all over you.

<<20>>
```

</details>

### Step 228: `Bystander: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bystander

Same on both (10 lines).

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

<<19>>
```

</details>

### Step 229: `Harnessimp: slay lowgod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You slay him in cold blood!
You hear Lowgod's death cry.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slays you in cold blood!

<<624>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays Lowgod in cold blood!
You hear Lowgod's death cry.

<<38>>
```

</details>

#### Denied

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays Lowgod in cold blood!
You hear Lowgod's death cry.

<<20>>
```

</details>

### Step 230: `Lowgod: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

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
Bystander is resting here.
(White Aura) A healer is here, selling spells.

<<624>>
```

</details>

### Step 231: `Harnessimp: restore all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
All active players restored.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<624>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<19>>
```

</details>

#### Denied

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 232: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9, port 9.
RNG trace: 9 draws in 12 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 233: `Harnessimp: rngseed 1710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1710.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 234: `Harnessimp: deny`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Deny whom?

<<20>>
```

</details>

### Step 235: `Harnessimp: deny nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 236: `Harnessimp: deny monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Not on NPC's.

<<20>>
```

</details>

### Step 237: `Harnessimp: deny harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<20>>
```

</details>

### Step 238: `Harnessimp: deny denied`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
OK.
Denied has left the game.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Denied has left the game.

<<38>>
```

</details>

#### Denied

Same on both (5 lines).

<details><summary>output</summary>

```text

You are denied access!
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 239: `step 2`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 240: `Lowgod: deny harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<624>>
```

</details>

### Step 241: `Harnessimp: disconnect`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Disconnect whom?

<<20>>
```

</details>

### Step 242: `Harnessimp: disconnect nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 243: `Harnessimp: disconnect 9999`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 244: `Harnessimp: disconnect monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The monster doesn't have a descriptor.

<<20>>
```

</details>

### Step 245: `Harnessimp: disconnect bystander`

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

Bystander has lost his link.

<<624>>
```

</details>

#### Bystander

Same on both (2 lines).

<details><summary>output</summary>

```text
[connection closed]

```

</details>

### Step 246: `step 2`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 247: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     The corpse of Lowgod is lying here.
     The corpse of Bystander is lying here.
     The splattered brains of Bystander are lying here.
     The corpse of the monster is lying here.
     The sliced-off arm of the monster is lying here.
There is a monster leashed here.
Victim the Sentry is here.

<<20>>
```

</details>

### Step 248: `Harnessimp: snoop bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No descriptor to snoop.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'candusima'.

<<624>>
```

</details>

### Step 249: `Harnessimp: disconnect bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Bystander doesn't have a descriptor.

<<20>>
```

</details>

### Step 250: `Harnessimp: sockets bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No one by that name is connected.

<<20>>
```

</details>

### Step 251: `Harnessimp: force bystander say Said with no link.`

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

Bystander says 'Said with no link.'

<<624>>
```

</details>

### Step 252: `Harnessimp: pecho bystander Anyone there?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
personal> Anyone there?

<<20>>
```

</details>

### Step 253: `Harnessimp: transfer bystander 3001`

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

Bystander disappears in a mushroom cloud.

<<624>>
```

</details>

### Step 254: `Harnessimp: transfer bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Bystander arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander arrives from a puff of smoke.

<<38>>
```

</details>

### Step 255: `Harnessimp: freeze bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
FREEZE set.

<<20>>
```

</details>

### Step 256: `Harnessimp: freeze bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
FREEZE removed.

<<20>>
```

</details>

### Step 257: `Harnessimp: restore bystander`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 258: `login Bystander`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Bystander: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander has reconnected.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Bystander has reconnected.

<<38>>
```

</details>

#### Bystander

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Reconnecting. Type replay to see missed tells.

<<19>>
```

</details>

### Step 259: `Bystander: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bystander

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<19>>
```

</details>

### Step 260: `Bystander: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bystander

Same on both (16 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
     The corpse of Lowgod is lying here.
     The corpse of Bystander is lying here.
     The splattered brains of Bystander are lying here.
     The corpse of the monster is lying here.
     The sliced-off arm of the monster is lying here.
There is a monster leashed here.
Victim the Sentry is here.
Harnessimp the Swordpupil is here.

<<19>>
```

</details>

### Step 261: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 946, port 946.
RNG trace: 1032 draws in 829 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 262: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 279 draws in 233 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
