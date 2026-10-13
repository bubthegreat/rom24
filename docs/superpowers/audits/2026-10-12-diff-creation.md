# Differential run: `creation`

| | |
|---|---|
| Scenario | `creation` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 048a42e |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 35 hunks not allowed (0 timing), 99 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 61, 111, 164, 214, 267, 317, 370, 420, 473, 523, 576, 626, 679, 729, 782, 832, 885, 935, 988, 1038, 1092, 1142, 1195, 1245, 1298, 1348, 1401, 1451, 1505, 1555, 1611 |
| Steps | 1660, 2970 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 1 hunk, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | 2 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngseed 1100 | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Humage | 13 / 13 |  | 1 hunk, telnet |
| 9 | Humage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 90 / 90 | same |
| 11 | Humage: score | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Humage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Humage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Humage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Humage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Humage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Humage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Humage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Humage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Humage: train | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Humage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 22 | Humage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Humage: who | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Humage: where | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Humage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Humage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 27 | Humage: help | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Humage: prompt | 2 / 2 |  | same |
| 29 | Humage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Humage: prompt all | 2 / 2 |  | same |
| 31 | Humage: look | 2 / 2 |  | same |
| 32 | Humage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %… | 2 / 2 |  | same |
| 33 | Humage: look | 2 / 2 |  | same |
| 34 | Humage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Humage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Humage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Humage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Humage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Humage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Humage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Humage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Humage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Humage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Humage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Humage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Humage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Humage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Humage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Humage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Humage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Humage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Humage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Humage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Humage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 366 / 366 | same |
| 56 | Harnessimp: transfer Humage 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Humage: save | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Humage: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 59 | Humage: quit | 1 (closed) / 1 (closed) |  | same |
| 60 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 636 / 636 | same |
| 61 | login Humage | 5 / 5 |  | 1 hunk, telnet |
| 62 | Humage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 732 / 732 | same |
| 64 | Humage: score | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Humage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Humage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Humage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Humage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Humage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Humage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Humage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Humage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Humage: train | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Humage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 75 | Humage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Humage: who | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Humage: where | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Humage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Humage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 80 | Humage: help | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Humage: prompt | 2 / 2 |  | same |
| 82 | Humage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Humage: prompt all | 2 / 2 |  | same |
| 84 | Humage: look | 2 / 2 |  | same |
| 85 | Humage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %… | 2 / 2 |  | same |
| 86 | Humage: look | 2 / 2 |  | same |
| 87 | Humage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Humage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Humage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Humage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Humage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Humage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Humage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Humage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Humage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Humage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Humage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Humage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Humage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Humage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Humage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Humage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Humage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Humage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Humage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Humage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Humage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Humage: quit | 1 (closed) / 1 (closed) |  | same |
| 109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1020 / 1020 | same |
| 110 | Harnessimp: rngseed 1101 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | login Elfmage | 16 / 16 |  | 1 hunk, telnet |
| 112 | Elfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 92 / 92 | same |
| 114 | Elfmage: score | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Elfmage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Elfmage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Elfmage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Elfmage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Elfmage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Elfmage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Elfmage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Elfmage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Elfmage: train | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Elfmage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 125 | Elfmage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Elfmage: who | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Elfmage: where | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Elfmage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Elfmage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 130 | Elfmage: help | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Elfmage: prompt | 2 / 2 |  | same |
| 132 | Elfmage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Elfmage: prompt all | 2 / 2 |  | same |
| 134 | Elfmage: look | 2 / 2 |  | same |
| 135 | Elfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r … | 2 / 2 |  | same |
| 136 | Elfmage: look | 2 / 2 |  | same |
| 137 | Elfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Elfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Elfmage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Elfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Elfmage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Elfmage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Elfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Elfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Elfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Elfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Elfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Elfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Elfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Elfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Elfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Elfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Elfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Elfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Elfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Elfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Elfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 370 / 370 | same |
| 159 | Harnessimp: transfer Elfmage 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Elfmage: save | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Elfmage: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 162 | Elfmage: quit | 1 (closed) / 1 (closed) |  | same |
| 163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 728 / 728 | same |
| 164 | login Elfmage | 5 / 5 |  | 1 hunk, telnet |
| 165 | Elfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 728 / 728 | same |
| 167 | Elfmage: score | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Elfmage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Elfmage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Elfmage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Elfmage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Elfmage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Elfmage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Elfmage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Elfmage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Elfmage: train | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Elfmage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 178 | Elfmage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Elfmage: who | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Elfmage: where | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Elfmage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Elfmage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 183 | Elfmage: help | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Elfmage: prompt | 2 / 2 |  | same |
| 185 | Elfmage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Elfmage: prompt all | 2 / 2 |  | same |
| 187 | Elfmage: look | 2 / 2 |  | same |
| 188 | Elfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r … | 2 / 2 |  | same |
| 189 | Elfmage: look | 2 / 2 |  | same |
| 190 | Elfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Elfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Elfmage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Elfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Elfmage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Elfmage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Elfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Elfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Elfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Elfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Elfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Elfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Elfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Elfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Elfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Elfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Elfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Elfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Elfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Elfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Elfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Elfmage: quit | 1 (closed) / 1 (closed) |  | same |
| 212 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1004 / 1004 | same |
| 213 | Harnessimp: rngseed 1102 | 1 (prompt) / 1 (prompt) |  | same |
| 214 | login Dwarfmage | 13 / 13 |  | 1 hunk, telnet |
| 215 | Dwarfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 92 / 92 | same |
| 217 | Dwarfmage: score | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Dwarfmage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Dwarfmage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Dwarfmage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Dwarfmage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Dwarfmage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Dwarfmage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Dwarfmage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Dwarfmage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Dwarfmage: train | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Dwarfmage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 228 | Dwarfmage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Dwarfmage: who | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Dwarfmage: where | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Dwarfmage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Dwarfmage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 233 | Dwarfmage: help | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Dwarfmage: prompt | 2 / 2 |  | same |
| 235 | Dwarfmage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Dwarfmage: prompt all | 2 / 2 |  | same |
| 237 | Dwarfmage: look | 2 / 2 |  | same |
| 238 | Dwarfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 239 | Dwarfmage: look | 2 / 2 |  | same |
| 240 | Dwarfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Dwarfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Dwarfmage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Dwarfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Dwarfmage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Dwarfmage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Dwarfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Dwarfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Dwarfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Dwarfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Dwarfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Dwarfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Dwarfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Dwarfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Dwarfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Dwarfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Dwarfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Dwarfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Dwarfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Dwarfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Dwarfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 346 / 346 | same |
| 262 | Harnessimp: transfer Dwarfmage 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Dwarfmage: save | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Dwarfmage: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 265 | Dwarfmage: quit | 1 (closed) / 1 (closed) |  | same |
| 266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 733 / 733 | same |
| 267 | login Dwarfmage | 5 / 5 |  | 1 hunk, telnet |
| 268 | Dwarfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 733 / 733 | same |
| 270 | Dwarfmage: score | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Dwarfmage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Dwarfmage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Dwarfmage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Dwarfmage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Dwarfmage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Dwarfmage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Dwarfmage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Dwarfmage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Dwarfmage: train | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Dwarfmage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 281 | Dwarfmage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Dwarfmage: who | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Dwarfmage: where | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Dwarfmage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Dwarfmage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 286 | Dwarfmage: help | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Dwarfmage: prompt | 2 / 2 |  | same |
| 288 | Dwarfmage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Dwarfmage: prompt all | 2 / 2 |  | same |
| 290 | Dwarfmage: look | 2 / 2 |  | same |
| 291 | Dwarfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 292 | Dwarfmage: look | 2 / 2 |  | same |
| 293 | Dwarfmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Dwarfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Dwarfmage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Dwarfmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Dwarfmage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Dwarfmage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Dwarfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Dwarfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Dwarfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Dwarfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Dwarfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Dwarfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Dwarfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Dwarfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Dwarfmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Dwarfmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Dwarfmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Dwarfmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Dwarfmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Dwarfmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Dwarfmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Dwarfmage: quit | 1 (closed) / 1 (closed) |  | same |
| 315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1034 / 1034 | same |
| 316 | Harnessimp: rngseed 1103 | 1 (prompt) / 1 (prompt) |  | same |
| 317 | login Giantmage | 16 / 16 |  | 1 hunk, telnet |
| 318 | Giantmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 320 | Giantmage: score | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Giantmage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Giantmage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Giantmage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Giantmage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Giantmage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Giantmage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Giantmage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Giantmage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Giantmage: train | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Giantmage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 331 | Giantmage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Giantmage: who | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Giantmage: where | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Giantmage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Giantmage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 336 | Giantmage: help | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Giantmage: prompt | 2 / 2 |  | same |
| 338 | Giantmage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Giantmage: prompt all | 2 / 2 |  | same |
| 340 | Giantmage: look | 2 / 2 |  | same |
| 341 | Giantmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 342 | Giantmage: look | 2 / 2 |  | same |
| 343 | Giantmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Giantmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Giantmage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Giantmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Giantmage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Giantmage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Giantmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Giantmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Giantmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Giantmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Giantmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Giantmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Giantmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Giantmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Giantmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Giantmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Giantmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Giantmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Giantmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Giantmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Giantmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 492 / 492 | same |
| 365 | Harnessimp: transfer Giantmage 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Giantmage: save | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Giantmage: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 368 | Giantmage: quit | 1 (closed) / 1 (closed) |  | same |
| 369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 770 / 770 | same |
| 370 | login Giantmage | 5 / 5 |  | 1 hunk, telnet |
| 371 | Giantmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 770 / 770 | same |
| 373 | Giantmage: score | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Giantmage: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Giantmage: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Giantmage: skills | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Giantmage: spells | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Giantmage: groups | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Giantmage: affects | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Giantmage: worth | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Giantmage: practice | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Giantmage: train | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Giantmage: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 384 | Giantmage: weather | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Giantmage: who | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Giantmage: where | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Giantmage: exits | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Giantmage: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 389 | Giantmage: help | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Giantmage: prompt | 2 / 2 |  | same |
| 391 | Giantmage: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Giantmage: prompt all | 2 / 2 |  | same |
| 393 | Giantmage: look | 2 / 2 |  | same |
| 394 | Giantmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 395 | Giantmage: look | 2 / 2 |  | same |
| 396 | Giantmage: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Giantmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Giantmage: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Giantmage: alias | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Giantmage: sc | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Giantmage: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Giantmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Giantmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Giantmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Giantmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Giantmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Giantmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Giantmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Giantmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Giantmage: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Giantmage: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Giantmage: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Giantmage: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Giantmage: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Giantmage: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Giantmage: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Giantmage: quit | 1 (closed) / 1 (closed) |  | same |
| 418 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1060 / 1060 | same |
| 419 | Harnessimp: rngseed 1104 | 1 (prompt) / 1 (prompt) |  | same |
| 420 | login Humcleric | 13 / 13 |  | 1 hunk, telnet |
| 421 | Humcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 423 | Humcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Humcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Humcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Humcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Humcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Humcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Humcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Humcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Humcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Humcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Humcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 434 | Humcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Humcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Humcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Humcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Humcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 439 | Humcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Humcleric: prompt | 2 / 2 |  | same |
| 441 | Humcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Humcleric: prompt all | 2 / 2 |  | same |
| 443 | Humcleric: look | 2 / 2 |  | same |
| 444 | Humcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 445 | Humcleric: look | 2 / 2 |  | same |
| 446 | Humcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Humcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Humcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Humcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Humcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Humcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Humcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Humcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Humcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Humcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Humcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Humcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Humcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Humcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Humcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Humcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Humcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Humcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Humcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Humcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Humcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 383 / 383 | same |
| 468 | Harnessimp: transfer Humcleric 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Humcleric: save | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Humcleric: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 471 | Humcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 472 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 674 / 674 | same |
| 473 | login Humcleric | 5 / 5 |  | 1 hunk, telnet |
| 474 | Humcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 674 / 674 | same |
| 476 | Humcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Humcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Humcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Humcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Humcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Humcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Humcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Humcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Humcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Humcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Humcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 487 | Humcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Humcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Humcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Humcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Humcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 492 | Humcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Humcleric: prompt | 2 / 2 |  | same |
| 494 | Humcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Humcleric: prompt all | 2 / 2 |  | same |
| 496 | Humcleric: look | 2 / 2 |  | same |
| 497 | Humcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 498 | Humcleric: look | 2 / 2 |  | same |
| 499 | Humcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Humcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Humcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Humcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Humcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Humcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Humcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Humcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Humcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Humcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Humcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Humcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Humcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Humcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Humcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Humcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Humcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Humcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Humcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Humcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Humcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Humcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 521 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1054 / 1054 | same |
| 522 | Harnessimp: rngseed 1105 | 1 (prompt) / 1 (prompt) |  | same |
| 523 | login Elfcleric | 13 / 13 |  | 1 hunk, telnet |
| 524 | Elfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 92 / 92 | same |
| 526 | Elfcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Elfcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Elfcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Elfcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Elfcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Elfcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Elfcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Elfcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Elfcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Elfcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Elfcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 537 | Elfcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Elfcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Elfcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Elfcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Elfcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 542 | Elfcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Elfcleric: prompt | 2 / 2 |  | same |
| 544 | Elfcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Elfcleric: prompt all | 2 / 2 |  | same |
| 546 | Elfcleric: look | 2 / 2 |  | same |
| 547 | Elfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 548 | Elfcleric: look | 2 / 2 |  | same |
| 549 | Elfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Elfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Elfcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Elfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Elfcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Elfcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Elfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Elfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Elfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Elfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Elfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Elfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Elfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Elfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Elfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Elfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Elfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Elfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Elfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Elfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Elfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 390 / 390 | same |
| 571 | Harnessimp: transfer Elfcleric 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Elfcleric: save | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Elfcleric: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 574 | Elfcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 575 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 691 / 691 | same |
| 576 | login Elfcleric | 5 / 5 |  | 1 hunk, telnet |
| 577 | Elfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 691 / 691 | same |
| 579 | Elfcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Elfcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Elfcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Elfcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Elfcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Elfcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Elfcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Elfcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Elfcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Elfcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Elfcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 590 | Elfcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Elfcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Elfcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Elfcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Elfcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 595 | Elfcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Elfcleric: prompt | 2 / 2 |  | same |
| 597 | Elfcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Elfcleric: prompt all | 2 / 2 |  | same |
| 599 | Elfcleric: look | 2 / 2 |  | same |
| 600 | Elfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %… | 2 / 2 |  | same |
| 601 | Elfcleric: look | 2 / 2 |  | same |
| 602 | Elfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Elfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Elfcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Elfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Elfcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Elfcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Elfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Elfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Elfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Elfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Elfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Elfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Elfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Elfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Elfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Elfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Elfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Elfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Elfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Elfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Elfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Elfcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 624 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1078 / 1078 | same |
| 625 | Harnessimp: rngseed 1106 | 1 (prompt) / 1 (prompt) |  | same |
| 626 | login Dwarfcleric | 16 / 16 |  | 1 hunk, telnet |
| 627 | Dwarfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 629 | Dwarfcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Dwarfcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Dwarfcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Dwarfcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Dwarfcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Dwarfcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Dwarfcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Dwarfcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Dwarfcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Dwarfcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Dwarfcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 640 | Dwarfcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Dwarfcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Dwarfcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Dwarfcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Dwarfcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 645 | Dwarfcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Dwarfcleric: prompt | 2 / 2 |  | same |
| 647 | Dwarfcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Dwarfcleric: prompt all | 2 / 2 |  | same |
| 649 | Dwarfcleric: look | 2 / 2 |  | same |
| 650 | Dwarfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e>… | 2 / 2 |  | same |
| 651 | Dwarfcleric: look | 2 / 2 |  | same |
| 652 | Dwarfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Dwarfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Dwarfcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Dwarfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Dwarfcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Dwarfcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Dwarfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Dwarfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Dwarfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Dwarfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Dwarfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Dwarfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Dwarfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Dwarfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Dwarfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Dwarfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Dwarfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Dwarfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Dwarfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Dwarfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Dwarfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 391 / 391 | same |
| 674 | Harnessimp: transfer Dwarfcleric 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Dwarfcleric: save | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Dwarfcleric: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 677 | Dwarfcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 678 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 689 / 689 | same |
| 679 | login Dwarfcleric | 5 / 5 |  | 1 hunk, telnet |
| 680 | Dwarfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 780 / 780 | same |
| 682 | Dwarfcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Dwarfcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Dwarfcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Dwarfcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Dwarfcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Dwarfcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Dwarfcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Dwarfcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Dwarfcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Dwarfcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Dwarfcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 693 | Dwarfcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Dwarfcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Dwarfcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Dwarfcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Dwarfcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 698 | Dwarfcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Dwarfcleric: prompt | 2 / 2 |  | same |
| 700 | Dwarfcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Dwarfcleric: prompt all | 2 / 2 |  | same |
| 702 | Dwarfcleric: look | 2 / 2 |  | same |
| 703 | Dwarfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e>… | 2 / 2 |  | same |
| 704 | Dwarfcleric: look | 2 / 2 |  | same |
| 705 | Dwarfcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Dwarfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Dwarfcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Dwarfcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Dwarfcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Dwarfcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Dwarfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Dwarfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Dwarfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Dwarfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Dwarfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Dwarfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Dwarfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Dwarfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Dwarfcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Dwarfcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Dwarfcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Dwarfcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Dwarfcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Dwarfcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Dwarfcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Dwarfcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 727 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1069 / 1069 | same |
| 728 | Harnessimp: rngseed 1107 | 1 (prompt) / 1 (prompt) |  | same |
| 729 | login Giantcleric | 16 / 16 |  | 1 hunk, telnet |
| 730 | Giantcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 100 / 100 | same |
| 732 | Giantcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Giantcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Giantcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Giantcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Giantcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Giantcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Giantcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Giantcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Giantcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Giantcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Giantcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 743 | Giantcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Giantcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Giantcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Giantcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Giantcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 748 | Giantcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Giantcleric: prompt | 2 / 2 |  | same |
| 750 | Giantcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Giantcleric: prompt all | 2 / 2 |  | same |
| 752 | Giantcleric: look | 2 / 2 |  | same |
| 753 | Giantcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e>… | 2 / 2 |  | same |
| 754 | Giantcleric: look | 2 / 2 |  | same |
| 755 | Giantcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Giantcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Giantcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Giantcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Giantcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Giantcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Giantcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Giantcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Giantcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Giantcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Giantcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Giantcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Giantcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Giantcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Giantcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Giantcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Giantcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Giantcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Giantcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Giantcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Giantcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 373 / 373 | same |
| 777 | Harnessimp: transfer Giantcleric 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Giantcleric: save | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Giantcleric: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 780 | Giantcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 781 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 650 / 650 | same |
| 782 | login Giantcleric | 5 / 5 |  | 1 hunk, telnet |
| 783 | Giantcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 745 / 745 | same |
| 785 | Giantcleric: score | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Giantcleric: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Giantcleric: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Giantcleric: skills | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Giantcleric: spells | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Giantcleric: groups | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Giantcleric: affects | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Giantcleric: worth | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Giantcleric: practice | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Giantcleric: train | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Giantcleric: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 796 | Giantcleric: weather | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Giantcleric: who | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Giantcleric: where | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Giantcleric: exits | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Giantcleric: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 801 | Giantcleric: help | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Giantcleric: prompt | 2 / 2 |  | same |
| 803 | Giantcleric: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Giantcleric: prompt all | 2 / 2 |  | same |
| 805 | Giantcleric: look | 2 / 2 |  | same |
| 806 | Giantcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e>… | 2 / 2 |  | same |
| 807 | Giantcleric: look | 2 / 2 |  | same |
| 808 | Giantcleric: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Giantcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Giantcleric: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Giantcleric: alias | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Giantcleric: sc | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Giantcleric: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Giantcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Giantcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Giantcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Giantcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Giantcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Giantcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Giantcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Giantcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Giantcleric: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Giantcleric: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Giantcleric: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Giantcleric: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Giantcleric: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Giantcleric: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Giantcleric: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Giantcleric: quit | 1 (closed) / 1 (closed) |  | same |
| 830 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1021 / 1021 | same |
| 831 | Harnessimp: rngseed 1108 | 1 (prompt) / 1 (prompt) |  | same |
| 832 | login Humthief | 13 / 13 |  | 1 hunk, telnet |
| 833 | Humthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 835 | Humthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Humthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Humthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Humthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Humthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Humthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Humthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Humthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Humthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Humthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Humthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 846 | Humthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Humthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Humthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Humthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Humthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 851 | Humthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Humthief: prompt | 2 / 2 |  | same |
| 853 | Humthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Humthief: prompt all | 2 / 2 |  | same |
| 855 | Humthief: look | 2 / 2 |  | same |
| 856 | Humthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r… | 2 / 2 |  | same |
| 857 | Humthief: look | 2 / 2 |  | same |
| 858 | Humthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Humthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Humthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Humthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Humthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Humthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Humthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Humthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Humthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Humthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Humthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Humthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Humthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Humthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Humthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Humthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Humthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Humthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Humthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Humthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Humthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 397 / 397 | same |
| 880 | Harnessimp: transfer Humthief 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Humthief: save | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Humthief: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 883 | Humthief: quit | 1 (closed) / 1 (closed) |  | same |
| 884 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 804 / 804 | same |
| 885 | login Humthief | 5 / 5 |  | 1 hunk, telnet |
| 886 | Humthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 804 / 804 | same |
| 888 | Humthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Humthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Humthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Humthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Humthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Humthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Humthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Humthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Humthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Humthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Humthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 899 | Humthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Humthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Humthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Humthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Humthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 904 | Humthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Humthief: prompt | 2 / 2 |  | same |
| 906 | Humthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Humthief: prompt all | 2 / 2 |  | same |
| 908 | Humthief: look | 2 / 2 |  | same |
| 909 | Humthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r… | 2 / 2 |  | same |
| 910 | Humthief: look | 2 / 2 |  | same |
| 911 | Humthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Humthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Humthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Humthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Humthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Humthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Humthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Humthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Humthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Humthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Humthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Humthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Humthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Humthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Humthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Humthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Humthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Humthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Humthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Humthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Humthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Humthief: quit | 1 (closed) / 1 (closed) |  | same |
| 933 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1108 / 1108 | same |
| 934 | Harnessimp: rngseed 1109 | 1 (prompt) / 1 (prompt) |  | same |
| 935 | login Elfthief | 16 / 16 |  | 1 hunk, telnet |
| 936 | Elfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 938 | Elfthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Elfthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Elfthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Elfthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Elfthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Elfthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Elfthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Elfthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Elfthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Elfthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Elfthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 949 | Elfthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Elfthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Elfthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Elfthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Elfthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 954 | Elfthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Elfthief: prompt | 2 / 2 |  | same |
| 956 | Elfthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Elfthief: prompt all | 2 / 2 |  | same |
| 958 | Elfthief: look | 2 / 2 |  | same |
| 959 | Elfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r… | 2 / 2 |  | same |
| 960 | Elfthief: look | 2 / 2 |  | same |
| 961 | Elfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Elfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Elfthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Elfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Elfthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Elfthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Elfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Elfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Elfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Elfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Elfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Elfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Elfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Elfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Elfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Elfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Elfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Elfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Elfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Elfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Elfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 397 / 397 | same |
| 983 | Harnessimp: transfer Elfthief 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Elfthief: save | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Elfthief: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 986 | Elfthief: quit | 1 (closed) / 1 (closed) |  | same |
| 987 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 807 / 807 | same |
| 988 | login Elfthief | 5 / 5 |  | 1 hunk, telnet |
| 989 | Elfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 807 / 807 | same |
| 991 | Elfthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Elfthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Elfthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Elfthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Elfthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Elfthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Elfthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Elfthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Elfthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Elfthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Elfthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1002 | Elfthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Elfthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Elfthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Elfthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Elfthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1007 | Elfthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Elfthief: prompt | 2 / 2 |  | same |
| 1009 | Elfthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Elfthief: prompt all | 2 / 2 |  | same |
| 1011 | Elfthief: look | 2 / 2 |  | same |
| 1012 | Elfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r… | 2 / 2 |  | same |
| 1013 | Elfthief: look | 2 / 2 |  | same |
| 1014 | Elfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Elfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Elfthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Elfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Elfthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Elfthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Elfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Elfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Elfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Elfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Elfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Elfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Elfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Elfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Elfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Elfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Elfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Elfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Elfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Elfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Elfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Elfthief: quit | 1 (closed) / 1 (closed) |  | same |
| 1036 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1091 / 1091 | same |
| 1037 | Harnessimp: rngseed 1110 | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | login Dwarfthief | 13 / 13 |  | 1 hunk, telnet |
| 1039 | Dwarfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 1041 | Dwarfthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Dwarfthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Dwarfthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Dwarfthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Dwarfthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Dwarfthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Dwarfthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Dwarfthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Dwarfthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Dwarfthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Dwarfthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1052 | Dwarfthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Dwarfthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Dwarfthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Dwarfthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Dwarfthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1057 | Dwarfthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Dwarfthief: prompt | 2 / 2 |  | same |
| 1059 | Dwarfthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Dwarfthief: prompt all | 2 / 2 |  | same |
| 1061 | Dwarfthief: look | 2 / 2 |  | same |
| 1062 | Dwarfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1063 | Dwarfthief: look | 2 / 2 |  | same |
| 1064 | Dwarfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Dwarfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Dwarfthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Dwarfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Dwarfthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Dwarfthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Dwarfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Dwarfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Dwarfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Dwarfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Dwarfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Dwarfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Dwarfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Dwarfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Dwarfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Dwarfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Dwarfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Dwarfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Dwarfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Dwarfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Dwarfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 510 / 510 | same |
| 1086 | Harnessimp: transfer Dwarfthief 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Dwarfthief: save | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Dwarfthief: wait_out | 45 (prompt) / 45 (prompt) |  | same |
| 1089 | Dwarfthief: wait_out | 4 (prompt) / 4 (prompt) |  | same |
| 1090 | Dwarfthief: quit | 1 (closed) / 1 (closed) |  | same |
| 1091 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 811 / 811 | same |
| 1092 | login Dwarfthief | 5 / 5 |  | 1 hunk, telnet |
| 1093 | Dwarfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 811 / 811 | same |
| 1095 | Dwarfthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Dwarfthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Dwarfthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Dwarfthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Dwarfthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Dwarfthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Dwarfthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Dwarfthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Dwarfthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Dwarfthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Dwarfthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1106 | Dwarfthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Dwarfthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Dwarfthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Dwarfthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Dwarfthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1111 | Dwarfthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Dwarfthief: prompt | 2 / 2 |  | same |
| 1113 | Dwarfthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Dwarfthief: prompt all | 2 / 2 |  | same |
| 1115 | Dwarfthief: look | 2 / 2 |  | same |
| 1116 | Dwarfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1117 | Dwarfthief: look | 2 / 2 |  | same |
| 1118 | Dwarfthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Dwarfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Dwarfthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Dwarfthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Dwarfthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Dwarfthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Dwarfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Dwarfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Dwarfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Dwarfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Dwarfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Dwarfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Dwarfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Dwarfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Dwarfthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Dwarfthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Dwarfthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Dwarfthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Dwarfthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Dwarfthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Dwarfthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Dwarfthief: quit | 1 (closed) / 1 (closed) |  | same |
| 1140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1103 / 1103 | same |
| 1141 | Harnessimp: rngseed 1111 | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | login Giantthief | 16 / 16 |  | 1 hunk, telnet |
| 1143 | Giantthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 1145 | Giantthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Giantthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Giantthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Giantthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Giantthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Giantthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Giantthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Giantthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Giantthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Giantthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Giantthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1156 | Giantthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Giantthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Giantthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Giantthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Giantthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1161 | Giantthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Giantthief: prompt | 2 / 2 |  | same |
| 1163 | Giantthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Giantthief: prompt all | 2 / 2 |  | same |
| 1165 | Giantthief: look | 2 / 2 |  | same |
| 1166 | Giantthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1167 | Giantthief: look | 2 / 2 |  | same |
| 1168 | Giantthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Giantthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Giantthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Giantthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Giantthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Giantthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Giantthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Giantthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Giantthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Giantthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Giantthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Giantthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Giantthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Giantthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Giantthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Giantthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Giantthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Giantthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Giantthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Giantthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Giantthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 397 / 397 | same |
| 1190 | Harnessimp: transfer Giantthief 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Giantthief: save | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Giantthief: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 1193 | Giantthief: quit | 1 (closed) / 1 (closed) |  | same |
| 1194 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 697 / 697 | same |
| 1195 | login Giantthief | 5 / 5 |  | 1 hunk, telnet |
| 1196 | Giantthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 799 / 799 | same |
| 1198 | Giantthief: score | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Giantthief: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Giantthief: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Giantthief: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Giantthief: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Giantthief: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Giantthief: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Giantthief: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Giantthief: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Giantthief: train | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Giantthief: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1209 | Giantthief: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Giantthief: who | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Giantthief: where | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Giantthief: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Giantthief: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1214 | Giantthief: help | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Giantthief: prompt | 2 / 2 |  | same |
| 1216 | Giantthief: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Giantthief: prompt all | 2 / 2 |  | same |
| 1218 | Giantthief: look | 2 / 2 |  | same |
| 1219 | Giantthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1220 | Giantthief: look | 2 / 2 |  | same |
| 1221 | Giantthief: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Giantthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Giantthief: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Giantthief: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Giantthief: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Giantthief: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Giantthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Giantthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Giantthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Giantthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Giantthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Giantthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Giantthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Giantthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Giantthief: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Giantthief: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Giantthief: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Giantthief: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Giantthief: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Giantthief: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Giantthief: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Giantthief: quit | 1 (closed) / 1 (closed) |  | same |
| 1243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1102 / 1102 | same |
| 1244 | Harnessimp: rngseed 1112 | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | login Humwarrior | 13 / 13 |  | 1 hunk, telnet |
| 1246 | Humwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 90 / 90 | same |
| 1248 | Humwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Humwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Humwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Humwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Humwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Humwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Humwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Humwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Humwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Humwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Humwarrior: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1259 | Humwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Humwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Humwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Humwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Humwarrior: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1264 | Humwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Humwarrior: prompt | 2 / 2 |  | same |
| 1266 | Humwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Humwarrior: prompt all | 2 / 2 |  | same |
| 1268 | Humwarrior: look | 2 / 2 |  | same |
| 1269 | Humwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1270 | Humwarrior: look | 2 / 2 |  | same |
| 1271 | Humwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Humwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Humwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Humwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Humwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Humwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Humwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Humwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Humwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Humwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Humwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Humwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Humwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Humwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Humwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Humwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Humwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Humwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Humwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Humwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Humwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 386 / 386 | same |
| 1293 | Harnessimp: transfer Humwarrior 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Humwarrior: save | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Humwarrior: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 1296 | Humwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 672 / 672 | same |
| 1298 | login Humwarrior | 5 / 5 |  | 1 hunk, telnet |
| 1299 | Humwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 774 / 774 | same |
| 1301 | Humwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Humwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Humwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Humwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Humwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Humwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Humwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Humwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Humwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Humwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Humwarrior: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1312 | Humwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Humwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Humwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Humwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Humwarrior: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1317 | Humwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Humwarrior: prompt | 2 / 2 |  | same |
| 1319 | Humwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Humwarrior: prompt all | 2 / 2 |  | same |
| 1321 | Humwarrior: look | 2 / 2 |  | same |
| 1322 | Humwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1323 | Humwarrior: look | 2 / 2 |  | same |
| 1324 | Humwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Humwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Humwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Humwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Humwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Humwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Humwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Humwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Humwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Humwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Humwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Humwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Humwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Humwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Humwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Humwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Humwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Humwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Humwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Humwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Humwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Humwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1346 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1059 / 1059 | same |
| 1347 | Harnessimp: rngseed 1113 | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | login Elfwarrior | 16 / 16 |  | 1 hunk, telnet |
| 1349 | Elfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 100 / 100 | same |
| 1351 | Elfwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Elfwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Elfwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Elfwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Elfwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Elfwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Elfwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Elfwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Elfwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Elfwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Elfwarrior: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1362 | Elfwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Elfwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Elfwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1365 | Elfwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Elfwarrior: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1367 | Elfwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Elfwarrior: prompt | 2 / 2 |  | same |
| 1369 | Elfwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Elfwarrior: prompt all | 2 / 2 |  | same |
| 1371 | Elfwarrior: look | 2 / 2 |  | same |
| 1372 | Elfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1373 | Elfwarrior: look | 2 / 2 |  | same |
| 1374 | Elfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Elfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Elfwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Elfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Elfwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Elfwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Elfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Elfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Elfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Elfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Elfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Elfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Elfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Elfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1388 | Elfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Elfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Elfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Elfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1392 | Elfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Elfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Elfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 398 / 398 | same |
| 1396 | Harnessimp: transfer Elfwarrior 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Elfwarrior: save | 1 (prompt) / 1 (prompt) |  | same |
| 1398 | Elfwarrior: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 1399 | Elfwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1400 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 696 / 696 | same |
| 1401 | login Elfwarrior | 5 / 5 |  | 1 hunk, telnet |
| 1402 | Elfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 797 / 797 | same |
| 1404 | Elfwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Elfwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Elfwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Elfwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Elfwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Elfwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Elfwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Elfwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Elfwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Elfwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Elfwarrior: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1415 | Elfwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Elfwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Elfwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Elfwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Elfwarrior: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1420 | Elfwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Elfwarrior: prompt | 2 / 2 |  | same |
| 1422 | Elfwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | Elfwarrior: prompt all | 2 / 2 |  | same |
| 1424 | Elfwarrior: look | 2 / 2 |  | same |
| 1425 | Elfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> … | 2 / 2 |  | same |
| 1426 | Elfwarrior: look | 2 / 2 |  | same |
| 1427 | Elfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1428 | Elfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1429 | Elfwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Elfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Elfwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Elfwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Elfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Elfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Elfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1436 | Elfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Elfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Elfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Elfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1440 | Elfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1441 | Elfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Elfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1443 | Elfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1444 | Elfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1445 | Elfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1446 | Elfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1447 | Elfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Elfwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1087 / 1087 | same |
| 1450 | Harnessimp: rngseed 1114 | 1 (prompt) / 1 (prompt) |  | same |
| 1451 | login Dwarfwarrior | 33 / 33 |  | 1 hunk, telnet |
| 1452 | Dwarfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1453 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 1454 | Dwarfwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1455 | Dwarfwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1456 | Dwarfwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1457 | Dwarfwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1458 | Dwarfwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1459 | Dwarfwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1460 | Dwarfwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Dwarfwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Dwarfwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Dwarfwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1464 | Dwarfwarrior: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1465 | Dwarfwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Dwarfwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Dwarfwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Dwarfwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Dwarfwarrior: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1470 | Dwarfwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Dwarfwarrior: prompt | 2 / 2 |  | same |
| 1472 | Dwarfwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Dwarfwarrior: prompt all | 2 / 2 |  | same |
| 1474 | Dwarfwarrior: look | 2 / 2 |  | same |
| 1475 | Dwarfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e… | 2 / 2 |  | same |
| 1476 | Dwarfwarrior: look | 2 / 2 |  | same |
| 1477 | Dwarfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Dwarfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Dwarfwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Dwarfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1481 | Dwarfwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1482 | Dwarfwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Dwarfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Dwarfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Dwarfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Dwarfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Dwarfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Dwarfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | Dwarfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1490 | Dwarfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1491 | Dwarfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1492 | Dwarfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1493 | Dwarfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1494 | Dwarfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Dwarfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | Dwarfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1497 | Dwarfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 483 / 483 | same |
| 1499 | Harnessimp: transfer Dwarfwarrior 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Dwarfwarrior: save | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Dwarfwarrior: wait_out | 31 (prompt) / 31 (prompt) |  | same |
| 1502 | Dwarfwarrior: wait_out | 18 (prompt) / 18 (prompt) |  | same |
| 1503 | Dwarfwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1504 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 876 / 876 | same |
| 1505 | login Dwarfwarrior | 5 / 5 |  | 1 hunk, telnet |
| 1506 | Dwarfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 876 / 876 | same |
| 1508 | Dwarfwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1509 | Dwarfwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1510 | Dwarfwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1511 | Dwarfwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1512 | Dwarfwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1513 | Dwarfwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1514 | Dwarfwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1515 | Dwarfwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1516 | Dwarfwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1517 | Dwarfwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1518 | Dwarfwarrior: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1519 | Dwarfwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1520 | Dwarfwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1521 | Dwarfwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1522 | Dwarfwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1523 | Dwarfwarrior: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1524 | Dwarfwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1525 | Dwarfwarrior: prompt | 2 / 2 |  | same |
| 1526 | Dwarfwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1527 | Dwarfwarrior: prompt all | 2 / 2 |  | same |
| 1528 | Dwarfwarrior: look | 2 / 2 |  | same |
| 1529 | Dwarfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e… | 2 / 2 |  | same |
| 1530 | Dwarfwarrior: look | 2 / 2 |  | same |
| 1531 | Dwarfwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1532 | Dwarfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1533 | Dwarfwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1534 | Dwarfwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1535 | Dwarfwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1536 | Dwarfwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1537 | Dwarfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1538 | Dwarfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1539 | Dwarfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1540 | Dwarfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1541 | Dwarfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1542 | Dwarfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1543 | Dwarfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1544 | Dwarfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1545 | Dwarfwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1546 | Dwarfwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1547 | Dwarfwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1548 | Dwarfwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1549 | Dwarfwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1550 | Dwarfwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1551 | Dwarfwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1552 | Dwarfwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1167 / 1167 | same |
| 1554 | Harnessimp: rngseed 1115 | 1 (prompt) / 1 (prompt) |  | same |
| 1555 | login Giantwarrior | 26 / 26 |  | 1 hunk, telnet |
| 1556 | Giantwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1557 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 1558 | Harnessimp: snoop Giantwarrior | 1 (prompt) / 1 (prompt) |  | same |
| 1559 | Giantwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1560 | Giantwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1561 | Giantwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1562 | Giantwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1563 | Giantwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1564 | Giantwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1565 | Giantwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1566 | Giantwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1567 | Giantwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1568 | Giantwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1569 | Giantwarrior: time | 1 (prompt) / 1 (prompt) |  | 4 allowed |
| 1570 | Giantwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1571 | Giantwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1572 | Giantwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1573 | Giantwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1574 | Giantwarrior: commands | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1575 | Giantwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1576 | Giantwarrior: prompt | 2 / 2 |  | same |
| 1577 | Giantwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1578 | Giantwarrior: prompt all | 2 / 2 |  | same |
| 1579 | Giantwarrior: look | 2 / 2 |  | same |
| 1580 | Giantwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e… | 2 / 2 |  | same |
| 1581 | Giantwarrior: look | 2 / 2 |  | same |
| 1582 | Giantwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1583 | Giantwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1584 | Giantwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1585 | Giantwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1586 | Giantwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1587 | Giantwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1588 | Giantwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1589 | Giantwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1590 | Giantwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1591 | Giantwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1592 | Giantwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1593 | Giantwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1594 | Giantwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1595 | Giantwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1596 | Giantwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1597 | Giantwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1598 | Giantwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1599 | Giantwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1600 | Giantwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1601 | Giantwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1602 | Giantwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1603 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 488 / 488 | same |
| 1604 | Harnessimp: transfer Giantwarrior 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 1605 | Giantwarrior: save | 1 (prompt) / 1 (prompt) |  | same |
| 1606 | Giantwarrior: wait_out | 32 (prompt) / 32 (prompt) |  | same |
| 1607 | Giantwarrior: wait_out | 16 (prompt) / 16 (prompt) |  | same |
| 1608 | Giantwarrior: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1609 | Giantwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1610 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 873 / 873 | same |
| 1611 | login Giantwarrior | 5 / 5 |  | 1 hunk, telnet |
| 1612 | Giantwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1613 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 873 / 873 | same |
| 1614 | Giantwarrior: score | 1 (prompt) / 1 (prompt) |  | same |
| 1615 | Giantwarrior: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 1616 | Giantwarrior: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 1617 | Giantwarrior: skills | 1 (prompt) / 1 (prompt) |  | same |
| 1618 | Giantwarrior: spells | 1 (prompt) / 1 (prompt) |  | same |
| 1619 | Giantwarrior: groups | 1 (prompt) / 1 (prompt) |  | same |
| 1620 | Giantwarrior: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1621 | Giantwarrior: worth | 1 (prompt) / 1 (prompt) |  | same |
| 1622 | Giantwarrior: practice | 1 (prompt) / 1 (prompt) |  | same |
| 1623 | Giantwarrior: train | 1 (prompt) / 1 (prompt) |  | same |
| 1624 | Giantwarrior: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 1625 | Giantwarrior: weather | 1 (prompt) / 1 (prompt) |  | same |
| 1626 | Giantwarrior: who | 1 (prompt) / 1 (prompt) |  | same |
| 1627 | Giantwarrior: where | 1 (prompt) / 1 (prompt) |  | same |
| 1628 | Giantwarrior: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1629 | Giantwarrior: commands | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 1630 | Giantwarrior: help | 1 (prompt) / 1 (prompt) |  | same |
| 1631 | Giantwarrior: prompt | 2 / 2 |  | same |
| 1632 | Giantwarrior: prompt | 1 (prompt) / 1 (prompt) |  | same |
| 1633 | Giantwarrior: prompt all | 2 / 2 |  | same |
| 1634 | Giantwarrior: look | 2 / 2 |  | same |
| 1635 | Giantwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e… | 2 / 2 |  | same |
| 1636 | Giantwarrior: look | 2 / 2 |  | same |
| 1637 | Giantwarrior: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 1638 | Giantwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1639 | Giantwarrior: alias sc score | 1 (prompt) / 1 (prompt) |  | same |
| 1640 | Giantwarrior: alias | 1 (prompt) / 1 (prompt) |  | same |
| 1641 | Giantwarrior: sc | 1 (prompt) / 1 (prompt) |  | same |
| 1642 | Giantwarrior: unalias sc | 1 (prompt) / 1 (prompt) |  | same |
| 1643 | Giantwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1644 | Giantwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1645 | Giantwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1646 | Giantwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1647 | Giantwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1648 | Giantwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1649 | Giantwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1650 | Giantwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1651 | Giantwarrior: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 1652 | Giantwarrior: autoexit | 1 (prompt) / 1 (prompt) |  | same |
| 1653 | Giantwarrior: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 1654 | Giantwarrior: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 1655 | Giantwarrior: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 1656 | Giantwarrior: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 1657 | Giantwarrior: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 1658 | Giantwarrior: quit | 1 (closed) / 1 (closed) |  | same |
| 1659 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1160 / 1160 | same |
| 1660 | final drain | 60 / 60 |  | same |

## Steps

### Step 1: `login Harnessimp`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Harnessimp: stock WILL ECHO after 'Give me a password for Harnessimp: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Harnessimp: ', WONT ECHO after ''.

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Harnessimp (Y/N)? New character.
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Harnessimp (Y/N)? New character.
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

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

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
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

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
Welcome Immortal!

You are responsible for following the laws of immortal behavior. These can
be found by typing 'help laws' or 'help commandments'.

* Excessive loading is not allowed, and is grounds for deletion.

* Asking for promotion is grounds for instant deletion.

* Type 'help jobs' to get some idea of what you should be doing.

 it Return to continue]

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 4.1 (changed) NOT ALLOWED @@
- [Hit Return to continue]
+ it Return to continue]
@@ hunk 4.2 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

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

### Step 6: `Harnessimp: goto 3001`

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

### Step 7: `Harnessimp: rngseed 1100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1100.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 8: `login Humage`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Humage: stock WILL ECHO after 'Give me a password for Humage: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Humage: ', WONT ECHO after ''.

#### Humage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Humage (Y/N)? New character.
Give me a password for Humage:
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
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Humage (Y/N)? New character.
Give me a password for Humage:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 8.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 9: `Humage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 90, port 90.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 11: `Humage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 12/132 pounds.
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 12: `Humage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 13: `Humage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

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

### Step 14: `Humage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text

Level  1: dagger              40%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 15: `Humage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<20>>
```

</details>

### Step 16: `Humage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (7 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          mage default
beguiling            combat               detection
enhancement          illusion             maladictions
protective           transportation       weather
Creation points: 40

<<20>>
```

</details>

### Step 17: `Humage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 18: `Humage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 19: `Humage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text
magic missile        1%  ventriloquate        1%  dagger              40%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 20: `Humage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 21: `Humage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 9 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:13:32 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 9 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:13:32 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 21.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 21.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:13:32 2023⏎LF
+The system time is Tue Nov 14 22:13:32 2023
```

### Step 22: `Humage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 23: `Humage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human Mag] Humage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 24: `Humage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Humage                       Entrance to Mud School

<<20>>
```

</details>

### Step 25: `Humage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 26: `Humage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 26.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 27: `Humage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 28: `Humage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 29: `Humage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 30: `Humage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 31: `Humage: look`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 32: `Humage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 33: `Humage: look`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 34: `Humage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 35: `Humage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 36: `Humage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 37: `Humage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 38: `Humage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 12/132 pounds.
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 39: `Humage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 40: `Humage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 41: `Humage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 42: `Humage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 43: `Humage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 44: `Humage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 45: `Humage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 46: `Humage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 47: `Humage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 48: `Humage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 49: `Humage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 50: `Humage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 51: `Humage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 52: `Humage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 53: `Humage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 54: `Humage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 55: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 366, port 366.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 56: `Harnessimp: transfer Humage 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Humage

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 57: `Humage: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 58: `Humage: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Humage

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 59: `Humage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 60: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 636, port 636.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 61: `login Humage`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Humage: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Humage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 61.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 62: `Humage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 63: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 732, port 732.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 64: `Humage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 12/132 pounds.
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 65: `Humage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 66: `Humage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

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

### Step 67: `Humage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text

Level  1: dagger              40%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 68: `Humage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<20>>
```

</details>

### Step 69: `Humage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (7 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          mage default
beguiling            combat               detection
enhancement          illusion             maladictions
protective           transportation       weather
Creation points: 40

<<20>>
```

</details>

### Step 70: `Humage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 71: `Humage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 72: `Humage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text
magic missile        1%  ventriloquate        1%  dagger              40%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 73: `Humage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 74: `Humage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 9 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:13:59 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 9 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:13:59 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 74.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 74.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:13:59 2023⏎LF
+The system time is Tue Nov 14 22:13:59 2023
```

### Step 75: `Humage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 76: `Humage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human Mag] Humage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 77: `Humage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Humage                       Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 78: `Humage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 79: `Humage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 79.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 80: `Humage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 81: `Humage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 82: `Humage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 83: `Humage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 84: `Humage: look`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 85: `Humage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 86: `Humage: look`

Passes: stock 2, port 2 (ran 2).

#### Humage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 87: `Humage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 88: `Humage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 89: `Humage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 90: `Humage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 91: `Humage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 12/132 pounds.
Str: 13(13)  Int: 16(16)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 92: `Humage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 93: `Humage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 94: `Humage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 95: `Humage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 96: `Humage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 97: `Humage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 98: `Humage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 99: `Humage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 100: `Humage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 101: `Humage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 102: `Humage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 103: `Humage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 104: `Humage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 105: `Humage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 106: `Humage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 107: `Humage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 108: `Humage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 109: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1020, port 1020.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 110: `Harnessimp: rngseed 1101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1101.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 111: `login Elfmage`

Passes: stock 16, port 16 (ran 16).

Telnet differs for Elfmage: stock WILL ECHO after 'Give me a password for Elfmage: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Elfmage: ', WONT ECHO after ''.

#### Elfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Elfmage (Y/N)? New character.
Give me a password for Elfmage:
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
mage default       40    weaponsmaster      40    beguiling          4
combat             6     creation           4     detection          4
draconian          8     enchantment        6     enhancement        5
illusion           4     maladictions       5     protective         4
transportation     4     weather            4

skill              cp    skill              cp    skill              cp
axe                6     flail              6     mace               5
polearm            6     shield block       6     spear              4
sword              5     whip               6     dodge              8
enhanced damage    10    hand to hand       8     parry              8
second attack      10    fast healing       8     haggle             5
lore               6     meditation         5     peek               5
pick lock          8

Creation points: 5
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
combat group added
Choice (add,drop,list,help)?
weaponsmaster group added
Choice (add,drop,list,help)?
Creation points: 51
Experience per level: 1550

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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Elfmage (Y/N)? New character.
Give me a password for Elfmage:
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
mage default       40    weaponsmaster      40    beguiling          4
combat             6     creation           4     detection          4
draconian          8     enchantment        6     enhancement        5
illusion           4     maladictions       5     protective         4
transportation     4     weather            4

skill              cp    skill              cp    skill              cp
axe                6     flail              6     mace               5
polearm            6     shield block       6     spear              4
sword              5     whip               6     dodge              8
enhanced damage    10    hand to hand       8     parry              8
second attack      10    fast healing       8     haggle             5
lore               6     meditation         5     peek               5
pick lock          8

Creation points: 5
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
combat group added
Choice (add,drop,list,help)?
weaponsmaster group added
Choice (add,drop,list,help)?
Creation points: 51
Experience per level: 1550

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 111.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 112: `Elfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 113: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 92, port 92.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 114: `Elfmage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 14/132 pounds.
Str: 12(12)  Int: 17(17)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1550 exp, and have 0 gold and 0 silver coins.
You need 1550 exp to level.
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

### Step 115: `Elfmage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 116: `Elfmage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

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

### Step 117: `Elfmage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      spear                1%
          sword               40%      whip                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 118: `Elfmage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana

<<20>>
```

</details>

### Step 119: `Elfmage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          weaponsmaster
combat
Creation points: 51

<<20>>
```

</details>

### Step 120: `Elfmage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 121: `Elfmage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1550 experience (1550 exp to level).

<<20>>
```

</details>

### Step 122: `Elfmage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (8 lines).

<details><summary>output</summary>

```text
magic missile        1%  axe                  1%  dagger               1%
flail                1%  mace                 1%  polearm              1%
spear                1%  sword               40%  whip                 1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 123: `Elfmage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 124: `Elfmage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 9 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:14:17 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 9 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:14:17 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 124.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 124.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:14:17 2023⏎LF
+The system time is Tue Nov 14 22:14:17 2023
```

### Step 125: `Elfmage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 126: `Elfmage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Mag] Elfmage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 127: `Elfmage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Elfmage                      Entrance to Mud School

<<20>>
```

</details>

### Step 128: `Elfmage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 129: `Elfmage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 129.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 130: `Elfmage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 131: `Elfmage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 132: `Elfmage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 133: `Elfmage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 134: `Elfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 135: `Elfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1550xp 1550tnl 0g 0silver neutral
```

</details>

### Step 136: `Elfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1550xp 1550tnl 0g 0silver neutral
```

</details>

### Step 137: `Elfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 138: `Elfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 139: `Elfmage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 140: `Elfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 141: `Elfmage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 14/132 pounds.
Str: 12(12)  Int: 17(17)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1550 exp, and have 0 gold and 0 silver coins.
You need 1550 exp to level.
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

### Step 142: `Elfmage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 143: `Elfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 144: `Elfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 145: `Elfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 146: `Elfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 147: `Elfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 148: `Elfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 149: `Elfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 150: `Elfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 151: `Elfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 152: `Elfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 153: `Elfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 154: `Elfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 155: `Elfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 156: `Elfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 157: `Elfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 370, port 370.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 159: `Harnessimp: transfer Elfmage 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Elfmage

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 160: `Elfmage: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 161: `Elfmage: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Elfmage

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 162: `Elfmage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 728, port 728.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 164: `login Elfmage`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Elfmage: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Elfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 164.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 165: `Elfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 166: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 728, port 728.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 167: `Elfmage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 14/132 pounds.
Str: 12(12)  Int: 17(17)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1550 exp, and have 0 gold and 0 silver coins.
You need 1550 exp to level.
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

### Step 168: `Elfmage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 169: `Elfmage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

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

### Step 170: `Elfmage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      spear                1%
          sword               40%      whip                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 171: `Elfmage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana

<<20>>
```

</details>

### Step 172: `Elfmage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          weaponsmaster
combat
Creation points: 51

<<20>>
```

</details>

### Step 173: `Elfmage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 174: `Elfmage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1550 experience (1550 exp to level).

<<20>>
```

</details>

### Step 175: `Elfmage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (8 lines).

<details><summary>output</summary>

```text
magic missile        1%  axe                  1%  dagger               1%
flail                1%  mace                 1%  polearm              1%
spear                1%  sword               40%  whip                 1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 176: `Elfmage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 177: `Elfmage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:14:44 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:14:44 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 177.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 177.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:14:44 2023⏎LF
+The system time is Tue Nov 14 22:14:44 2023
```

### Step 178: `Elfmage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 179: `Elfmage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Mag] Elfmage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 180: `Elfmage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Elfmage                      Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 181: `Elfmage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 182: `Elfmage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 182.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 183: `Elfmage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 184: `Elfmage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 185: `Elfmage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 186: `Elfmage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 187: `Elfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 188: `Elfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1550xp 1550tnl 0g 0silver neutral
```

</details>

### Step 189: `Elfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Elfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1550xp 1550tnl 0g 0silver neutral
```

</details>

### Step 190: `Elfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 191: `Elfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 192: `Elfmage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 193: `Elfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 194: `Elfmage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 14/132 pounds.
Str: 12(12)  Int: 17(17)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1550 exp, and have 0 gold and 0 silver coins.
You need 1550 exp to level.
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

### Step 195: `Elfmage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 196: `Elfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 197: `Elfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 198: `Elfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 199: `Elfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 200: `Elfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 201: `Elfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 202: `Elfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 203: `Elfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 204: `Elfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 205: `Elfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 206: `Elfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 207: `Elfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 208: `Elfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 209: `Elfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 210: `Elfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 211: `Elfmage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 212: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1004, port 1004.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 213: `Harnessimp: rngseed 1102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1102.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 214: `login Dwarfmage`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Dwarfmage: stock WILL ECHO after 'Give me a password for Dwarfmage: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Dwarfmage: ', WONT ECHO after ''.

#### Dwarfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Dwarfmage (Y/N)? New character.
Give me a password for Dwarfmage:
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
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Dwarfmage (Y/N)? New character.
Give me a password for Dwarfmage:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 214.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 215: `Dwarfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 216: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 92, port 92.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 217: `Dwarfmage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 12/142 pounds.
Str: 14(14)  Int: 15(15)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 2100 exp, and have 0 gold and 0 silver coins.
You need 2100 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 218: `Dwarfmage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 219: `Dwarfmage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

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

### Step 220: `Dwarfmage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text

Level  1: dagger              40%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 221: `Dwarfmage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<20>>
```

</details>

### Step 222: `Dwarfmage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (7 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          mage default
beguiling            combat               detection
enhancement          illusion             maladictions
protective           transportation       weather
Creation points: 48

<<20>>
```

</details>

### Step 223: `Dwarfmage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 224: `Dwarfmage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 2100 experience (2100 exp to level).

<<20>>
```

</details>

### Step 225: `Dwarfmage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
magic missile        1%  ventriloquate        1%  dagger              40%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 226: `Dwarfmage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 227: `Dwarfmage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:15:01 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:15:01 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 227.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 227.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:15:01 2023⏎LF
+The system time is Tue Nov 14 22:15:01 2023
```

### Step 228: `Dwarfmage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 229: `Dwarfmage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf Mag] Dwarfmage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 230: `Dwarfmage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfmage                    Entrance to Mud School

<<20>>
```

</details>

### Step 231: `Dwarfmage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 232: `Dwarfmage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 232.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 233: `Dwarfmage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 234: `Dwarfmage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 235: `Dwarfmage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 236: `Dwarfmage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 237: `Dwarfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 238: `Dwarfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 2100xp 2100tnl 0g 0silver evil
```

</details>

### Step 239: `Dwarfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 2100xp 2100tnl 0g 0silver evil
```

</details>

### Step 240: `Dwarfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 241: `Dwarfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 242: `Dwarfmage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 243: `Dwarfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 244: `Dwarfmage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 12/142 pounds.
Str: 14(14)  Int: 15(15)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 2100 exp, and have 0 gold and 0 silver coins.
You need 2100 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 245: `Dwarfmage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 246: `Dwarfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 247: `Dwarfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 248: `Dwarfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 249: `Dwarfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 250: `Dwarfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 251: `Dwarfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 252: `Dwarfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 253: `Dwarfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 254: `Dwarfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 255: `Dwarfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 256: `Dwarfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 257: `Dwarfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 258: `Dwarfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 259: `Dwarfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 260: `Dwarfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 261: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 346, port 346.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 262: `Harnessimp: transfer Dwarfmage 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Dwarfmage

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 263: `Dwarfmage: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 264: `Dwarfmage: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Dwarfmage

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 265: `Dwarfmage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 733, port 733.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 267: `login Dwarfmage`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Dwarfmage: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Dwarfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 267.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 268: `Dwarfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 269: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 733, port 733.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 270: `Dwarfmage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 12/142 pounds.
Str: 14(14)  Int: 15(15)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 2100 exp, and have 0 gold and 0 silver coins.
You need 2100 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 271: `Dwarfmage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 272: `Dwarfmage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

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

### Step 273: `Dwarfmage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text

Level  1: dagger              40%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 274: `Dwarfmage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<20>>
```

</details>

### Step 275: `Dwarfmage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (7 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          mage default
beguiling            combat               detection
enhancement          illusion             maladictions
protective           transportation       weather
Creation points: 48

<<20>>
```

</details>

### Step 276: `Dwarfmage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 277: `Dwarfmage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 2100 experience (2100 exp to level).

<<20>>
```

</details>

### Step 278: `Dwarfmage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
magic missile        1%  ventriloquate        1%  dagger              40%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 279: `Dwarfmage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 280: `Dwarfmage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 11 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:15:29 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 11 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:15:29 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 280.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 280.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:15:29 2023⏎LF
+The system time is Tue Nov 14 22:15:29 2023
```

### Step 281: `Dwarfmage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 282: `Dwarfmage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf Mag] Dwarfmage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 283: `Dwarfmage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfmage                    Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 284: `Dwarfmage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 285: `Dwarfmage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 285.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 286: `Dwarfmage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 287: `Dwarfmage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 288: `Dwarfmage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 289: `Dwarfmage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 290: `Dwarfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 291: `Dwarfmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 2100xp 2100tnl 0g 0silver evil
```

</details>

### Step 292: `Dwarfmage: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 2100xp 2100tnl 0g 0silver evil
```

</details>

### Step 293: `Dwarfmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 294: `Dwarfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 295: `Dwarfmage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 296: `Dwarfmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 297: `Dwarfmage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 12/142 pounds.
Str: 14(14)  Int: 15(15)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 2100 exp, and have 0 gold and 0 silver coins.
You need 2100 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 298: `Dwarfmage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 299: `Dwarfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 300: `Dwarfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 301: `Dwarfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 302: `Dwarfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 303: `Dwarfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 304: `Dwarfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 305: `Dwarfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 306: `Dwarfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 307: `Dwarfmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 308: `Dwarfmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 309: `Dwarfmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 310: `Dwarfmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 311: `Dwarfmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 312: `Dwarfmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 313: `Dwarfmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 314: `Dwarfmage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 315: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1034, port 1034.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 316: `Harnessimp: rngseed 1103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1103.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 317: `login Giantmage`

Passes: stock 16, port 16 (ran 16).

Telnet differs for Giantmage: stock WILL ECHO after 'Give me a password for Giantmage: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Giantmage: ', WONT ECHO after ''.

#### Giantmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Giantmage (Y/N)? New character.
Give me a password for Giantmage:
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
mage default       40    weaponsmaster      40    beguiling          4
combat             6     creation           4     detection          4
draconian          8     enchantment        6     enhancement        5
illusion           4     maladictions       5     protective         4
transportation     4     weather            4

skill              cp    skill              cp    skill              cp
axe                6     flail              6     mace               5
polearm            6     shield block       6     spear              4
sword              5     whip               6     dodge              8
enhanced damage    10    hand to hand       8     parry              8
second attack      10    haggle             5     lore               6
meditation         5     peek               5     pick lock          8

Creation points: 6
Experience per level: 2000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
mage default group added
Choice (add,drop,list,help)?
spear skill added
Choice (add,drop,list,help)?
Creation points: 50
Experience per level: 3000

Please pick a weapon from the following choices:
dagger staff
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Giantmage (Y/N)? New character.
Give me a password for Giantmage:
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
mage default       40    weaponsmaster      40    beguiling          4
combat             6     creation           4     detection          4
draconian          8     enchantment        6     enhancement        5
illusion           4     maladictions       5     protective         4
transportation     4     weather            4

skill              cp    skill              cp    skill              cp
axe                6     flail              6     mace               5
polearm            6     shield block       6     spear              4
sword              5     whip               6     dodge              8
enhanced damage    10    hand to hand       8     parry              8
second attack      10    haggle             5     lore               6
meditation         5     peek               5     pick lock          8

Creation points: 6
Experience per level: 2000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
mage default group added
Choice (add,drop,list,help)?
spear skill added
Choice (add,drop,list,help)?
Creation points: 50
Experience per level: 3000

Please pick a weapon from the following choices:
dagger staff
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 317.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 318: `Giantmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 319: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 320: `Giantmage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 12/167 pounds.
Str: 16(16)  Int: 14(14)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 3000 exp, and have 0 gold and 0 silver coins.
You need 3000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 321: `Giantmage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 322: `Giantmage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a sub issue staff

<<20>>
```

</details>

### Step 323: `Giantmage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text

Level  1: dagger               1%      spear               40%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 324: `Giantmage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<20>>
```

</details>

### Step 325: `Giantmage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (7 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          mage default
beguiling            combat               detection
enhancement          illusion             maladictions
protective           transportation       weather
Creation points: 50

<<20>>
```

</details>

### Step 326: `Giantmage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 327: `Giantmage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 3000 experience (3000 exp to level).

<<20>>
```

</details>

### Step 328: `Giantmage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
magic missile        1%  ventriloquate        1%  dagger               1%
spear               40%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 329: `Giantmage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 330: `Giantmage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 11 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:15:46 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 11 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:15:46 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 330.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 330.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:15:46 2023⏎LF
+The system time is Tue Nov 14 22:15:46 2023
```

### Step 331: `Giantmage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 332: `Giantmage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant Mag] Giantmage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 333: `Giantmage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Giantmage                    Entrance to Mud School

<<20>>
```

</details>

### Step 334: `Giantmage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 335: `Giantmage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 335.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 336: `Giantmage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 337: `Giantmage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 338: `Giantmage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 339: `Giantmage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 340: `Giantmage: look`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 341: `Giantmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 3000xp 3000tnl 0g 0silver good
```

</details>

### Step 342: `Giantmage: look`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 3000xp 3000tnl 0g 0silver good
```

</details>

### Step 343: `Giantmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 344: `Giantmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 345: `Giantmage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 346: `Giantmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 347: `Giantmage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 12/167 pounds.
Str: 16(16)  Int: 14(14)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 3000 exp, and have 0 gold and 0 silver coins.
You need 3000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 348: `Giantmage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 349: `Giantmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 350: `Giantmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 351: `Giantmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 352: `Giantmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 353: `Giantmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 354: `Giantmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 355: `Giantmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 356: `Giantmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 357: `Giantmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 358: `Giantmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 359: `Giantmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 360: `Giantmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 361: `Giantmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 362: `Giantmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 363: `Giantmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 364: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 492, port 492.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 365: `Harnessimp: transfer Giantmage 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Giantmage

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 366: `Giantmage: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 367: `Giantmage: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Giantmage

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 368: `Giantmage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 369: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 770, port 770.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 370: `login Giantmage`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Giantmage: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Giantmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 370.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 371: `Giantmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 372: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 770, port 770.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 373: `Giantmage: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 12/167 pounds.
Str: 16(16)  Int: 14(14)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 3000 exp, and have 0 gold and 0 silver coins.
You need 3000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 374: `Giantmage: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 375: `Giantmage: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a sub issue staff

<<20>>
```

</details>

### Step 376: `Giantmage: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text

Level  1: dagger               1%      spear               40%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 377: `Giantmage: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: magic missile        50 mana  ventriloquate        50 mana

<<20>>
```

</details>

### Step 378: `Giantmage: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (7 lines).

<details><summary>output</summary>

```text
rom basics           mage basics          mage default
beguiling            combat               detection
enhancement          illusion             maladictions
protective           transportation       weather
Creation points: 50

<<20>>
```

</details>

### Step 379: `Giantmage: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 380: `Giantmage: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 3000 experience (3000 exp to level).

<<20>>
```

</details>

### Step 381: `Giantmage: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
magic missile        1%  ventriloquate        1%  dagger               1%
spear               40%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 382: `Giantmage: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 383: `Giantmage: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 11 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:16:14 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 11 o'clock pm, Day of Deception, 23rd the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:16:14 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 383.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 383.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:16:14 2023⏎LF
+The system time is Tue Nov 14 22:16:14 2023
```

### Step 384: `Giantmage: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 385: `Giantmage: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant Mag] Giantmage the Apprentice of Magic
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 386: `Giantmage: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Giantmage                    Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 387: `Giantmage: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 388: `Giantmage: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 388.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 389: `Giantmage: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 390: `Giantmage: prompt`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 391: `Giantmage: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 392: `Giantmage: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 393: `Giantmage: look`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 394: `Giantmage: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 3000xp 3000tnl 0g 0silver good
```

</details>

### Step 395: `Giantmage: look`

Passes: stock 2, port 2 (ran 2).

#### Giantmage

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 3000xp 3000tnl 0g 0silver good
```

</details>

### Step 396: `Giantmage: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 397: `Giantmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 398: `Giantmage: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 399: `Giantmage: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 400: `Giantmage: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantmage the Apprentice of Magic, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: mage
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 12/167 pounds.
Str: 16(16)  Int: 14(14)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 3000 exp, and have 0 gold and 0 silver coins.
You need 3000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 401: `Giantmage: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 402: `Giantmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 403: `Giantmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 404: `Giantmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 405: `Giantmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 406: `Giantmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 407: `Giantmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 408: `Giantmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 409: `Giantmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 410: `Giantmage: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 411: `Giantmage: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 412: `Giantmage: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 413: `Giantmage: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 414: `Giantmage: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 415: `Giantmage: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 416: `Giantmage: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantmage

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 417: `Giantmage: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Giantmage

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 418: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1060, port 1060.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 419: `Harnessimp: rngseed 1104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1104.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 420: `login Humcleric`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Humcleric: stock WILL ECHO after 'Give me a password for Humcleric: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Humcleric: ', WONT ECHO after ''.

#### Humcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Humcleric (Y/N)? New character.
Give me a password for Humcleric:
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
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Humcleric (Y/N)? New character.
Give me a password for Humcleric:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 420.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 421: `Humcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 422: `Harnessimp: rngstat`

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

### Step 423: `Humcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humcleric the Believer, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 17/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 16(16)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 424: `Humcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 425: `Humcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue mace

<<20>>
```

</details>

### Step 426: `Humcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (7 lines).

<details><summary>output</summary>

```text

Level  1: flail                1%      mace                40%
          shield block         1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 427: `Humcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: cure light           50 mana

<<20>>
```

</details>

### Step 428: `Humcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        cleric default
attack               benedictions         creation
curative             detection            healing
maladictions         protective           transportation
weather
Creation points: 40

<<20>>
```

</details>

### Step 429: `Humcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 430: `Humcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 431: `Humcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
cure light           1%  flail                1%  mace                40%
shield block         1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 432: `Humcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 433: `Humcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 12 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:16:30 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 12 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:16:30 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 433.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 433.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:16:30 2023⏎LF
+The system time is Tue Nov 14 22:16:30 2023
```

### Step 434: `Humcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 435: `Humcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human Cle] Humcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 436: `Humcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Humcleric                    Entrance to Mud School

<<20>>
```

</details>

### Step 437: `Humcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 438: `Humcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 438.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 439: `Humcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 440: `Humcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 441: `Humcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 442: `Humcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 443: `Humcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 444: `Humcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver evil
```

</details>

### Step 445: `Humcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver evil
```

</details>

### Step 446: `Humcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 447: `Humcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 448: `Humcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 449: `Humcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 450: `Humcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humcleric the Believer, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 17/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 16(16)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 451: `Humcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 452: `Humcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 453: `Humcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 454: `Humcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 455: `Humcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 456: `Humcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 457: `Humcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 458: `Humcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 459: `Humcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 460: `Humcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 461: `Humcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 462: `Humcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 463: `Humcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 464: `Humcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 465: `Humcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 466: `Humcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 467: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 383, port 383.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 468: `Harnessimp: transfer Humcleric 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Humcleric

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 469: `Humcleric: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 470: `Humcleric: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Humcleric

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 471: `Humcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 472: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 674, port 674.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 473: `login Humcleric`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Humcleric: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Humcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 473.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 474: `Humcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 475: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 674, port 674.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 476: `Humcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humcleric the Believer, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 17/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 16(16)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 477: `Humcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 478: `Humcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue mace

<<20>>
```

</details>

### Step 479: `Humcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (7 lines).

<details><summary>output</summary>

```text

Level  1: flail                1%      mace                40%
          shield block         1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 480: `Humcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: cure light           50 mana

<<20>>
```

</details>

### Step 481: `Humcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        cleric default
attack               benedictions         creation
curative             detection            healing
maladictions         protective           transportation
weather
Creation points: 40

<<20>>
```

</details>

### Step 482: `Humcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 483: `Humcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 484: `Humcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
cure light           1%  flail                1%  mace                40%
shield block         1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 485: `Humcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 486: `Humcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 12 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:16:58 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 12 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:16:58 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 486.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 486.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:16:58 2023⏎LF
+The system time is Tue Nov 14 22:16:58 2023
```

### Step 487: `Humcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 488: `Humcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human Cle] Humcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 489: `Humcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Humcleric                    Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 490: `Humcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 491: `Humcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 491.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 492: `Humcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 493: `Humcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 494: `Humcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 495: `Humcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 496: `Humcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 497: `Humcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver evil
```

</details>

### Step 498: `Humcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Humcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver evil
```

</details>

### Step 499: `Humcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 500: `Humcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 501: `Humcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 502: `Humcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 503: `Humcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humcleric the Believer, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 17/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 16(16)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 504: `Humcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 505: `Humcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 506: `Humcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 507: `Humcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 508: `Humcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 509: `Humcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 510: `Humcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 511: `Humcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 512: `Humcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 513: `Humcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 514: `Humcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 515: `Humcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 516: `Humcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 517: `Humcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 518: `Humcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 519: `Humcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 520: `Humcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 521: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1054, port 1054.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 522: `Harnessimp: rngseed 1105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1105.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 523: `login Elfcleric`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Elfcleric: stock WILL ECHO after 'Give me a password for Elfcleric: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Elfcleric: ', WONT ECHO after ''.

#### Elfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Elfcleric (Y/N)? New character.
Give me a password for Elfcleric:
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
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Elfcleric (Y/N)? New character.
Give me a password for Elfcleric:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 523.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 524: `Elfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 525: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 92, port 92.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 526: `Elfcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfcleric the Believer, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 16(16)  Dex: 15(15)  Con: 11(11)
You have scored 1562 exp, and have 0 gold and 0 silver coins.
You need 1562 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 527: `Elfcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 528: `Elfcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue flail

<<20>>
```

</details>

### Step 529: `Elfcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text

Level  1: flail               40%      mace                 1%
          shield block         1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 530: `Elfcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: cure light           50 mana

<<20>>
```

</details>

### Step 531: `Elfcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        cleric default
attack               benedictions         creation
curative             detection            healing
maladictions         protective           transportation
weather
Creation points: 45

<<20>>
```

</details>

### Step 532: `Elfcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 533: `Elfcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1562 experience (1562 exp to level).

<<20>>
```

</details>

### Step 534: `Elfcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
cure light           1%  flail               40%  mace                 1%
shield block         1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 535: `Elfcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 536: `Elfcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 12 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:17:15 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 12 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:17:15 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 536.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 536.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:17:15 2023⏎LF
+The system time is Tue Nov 14 22:17:15 2023
```

### Step 537: `Elfcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 538: `Elfcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Cle] Elfcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 539: `Elfcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Elfcleric                    Entrance to Mud School

<<20>>
```

</details>

### Step 540: `Elfcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 541: `Elfcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 541.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 542: `Elfcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 543: `Elfcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 544: `Elfcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 545: `Elfcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 546: `Elfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 547: `Elfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1562xp 1562tnl 0g 0silver good
```

</details>

### Step 548: `Elfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1562xp 1562tnl 0g 0silver good
```

</details>

### Step 549: `Elfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 550: `Elfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 551: `Elfcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 552: `Elfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 553: `Elfcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfcleric the Believer, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 16(16)  Dex: 15(15)  Con: 11(11)
You have scored 1562 exp, and have 0 gold and 0 silver coins.
You need 1562 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 554: `Elfcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 555: `Elfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 556: `Elfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 557: `Elfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 558: `Elfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 559: `Elfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 560: `Elfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 561: `Elfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 562: `Elfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 563: `Elfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 564: `Elfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 565: `Elfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 566: `Elfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 567: `Elfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 568: `Elfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 569: `Elfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 570: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 390, port 390.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 571: `Harnessimp: transfer Elfcleric 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Elfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 572: `Elfcleric: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 573: `Elfcleric: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Elfcleric

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 574: `Elfcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 575: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 691, port 691.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 576: `login Elfcleric`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Elfcleric: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Elfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 576.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 577: `Elfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 578: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 691, port 691.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 579: `Elfcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfcleric the Believer, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 16(16)  Dex: 15(15)  Con: 11(11)
You have scored 1562 exp, and have 0 gold and 0 silver coins.
You need 1562 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 580: `Elfcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 581: `Elfcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue flail

<<20>>
```

</details>

### Step 582: `Elfcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text

Level  1: flail               40%      mace                 1%
          shield block         1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 583: `Elfcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: cure light           50 mana

<<20>>
```

</details>

### Step 584: `Elfcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        cleric default
attack               benedictions         creation
curative             detection            healing
maladictions         protective           transportation
weather
Creation points: 45

<<20>>
```

</details>

### Step 585: `Elfcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 586: `Elfcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1562 experience (1562 exp to level).

<<20>>
```

</details>

### Step 587: `Elfcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
cure light           1%  flail               40%  mace                 1%
shield block         1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 588: `Elfcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 589: `Elfcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 1 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:17:42 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 1 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:17:42 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 589.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 589.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:17:42 2023⏎LF
+The system time is Tue Nov 14 22:17:42 2023
```

### Step 590: `Elfcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 591: `Elfcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Cle] Elfcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 592: `Elfcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Elfcleric                    Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 593: `Elfcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 594: `Elfcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 594.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 595: `Elfcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 596: `Elfcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 597: `Elfcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 598: `Elfcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 599: `Elfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 600: `Elfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1562xp 1562tnl 0g 0silver good
```

</details>

### Step 601: `Elfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Elfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1562xp 1562tnl 0g 0silver good
```

</details>

### Step 602: `Elfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 603: `Elfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 604: `Elfcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 605: `Elfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 606: `Elfcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfcleric the Believer, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 16(16)  Dex: 15(15)  Con: 11(11)
You have scored 1562 exp, and have 0 gold and 0 silver coins.
You need 1562 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 607: `Elfcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 608: `Elfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 609: `Elfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 610: `Elfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 611: `Elfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 612: `Elfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 613: `Elfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 614: `Elfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 615: `Elfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 616: `Elfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 617: `Elfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 618: `Elfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 619: `Elfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 620: `Elfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 621: `Elfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 622: `Elfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 623: `Elfcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 624: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1078, port 1078.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 625: `Harnessimp: rngseed 1106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1106.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 626: `login Dwarfcleric`

Passes: stock 16, port 16 (ran 16).

Telnet differs for Dwarfcleric: stock WILL ECHO after 'Give me a password for Dwarfcleric: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Dwarfcleric: ', WONT ECHO after ''.

#### Dwarfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Dwarfcleric (Y/N)? New character.
Give me a password for Dwarfcleric:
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

Creation points: 8
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
weaponsmaster group added
Choice (add,drop,list,help)?
benedictions group added
Choice (add,drop,list,help)?
Creation points: 52
Experience per level: 1600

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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Dwarfcleric (Y/N)? New character.
Give me a password for Dwarfcleric:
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

Creation points: 8
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
weaponsmaster group added
Choice (add,drop,list,help)?
benedictions group added
Choice (add,drop,list,help)?
Creation points: 52
Experience per level: 1600

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 626.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 627: `Dwarfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 628: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 629: `Dwarfcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfcleric the Believer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 16/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 17(17)  Dex: 10(10)  Con: 15(15)
You have scored 1600 exp, and have 0 gold and 0 silver coins.
You need 1600 exp to level.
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

### Step 630: `Dwarfcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 631: `Dwarfcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue flail

<<20>>
```

</details>

### Step 632: `Dwarfcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail               40%      mace                 1%
          polearm              1%      spear                1%
          sword                1%      whip                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 633: `Dwarfcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 634: `Dwarfcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        weaponsmaster
benedictions
Creation points: 52

<<20>>
```

</details>

### Step 635: `Dwarfcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 636: `Dwarfcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1600 experience (1600 exp to level).

<<20>>
```

</details>

### Step 637: `Dwarfcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail               40%
mace                 1%  polearm              1%  spear                1%
sword                1%  whip                 1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 638: `Dwarfcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 639: `Dwarfcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 1 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:18:00 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 1 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:18:00 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 639.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 639.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:18:00 2023⏎LF
+The system time is Tue Nov 14 22:18:00 2023
```

### Step 640: `Dwarfcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 641: `Dwarfcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf Cle] Dwarfcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 642: `Dwarfcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfcleric                  Entrance to Mud School

<<20>>
```

</details>

### Step 643: `Dwarfcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 644: `Dwarfcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 644.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 645: `Dwarfcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 646: `Dwarfcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 647: `Dwarfcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 648: `Dwarfcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 649: `Dwarfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 650: `Dwarfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1600xp 1600tnl 0g 0silver neutral
```

</details>

### Step 651: `Dwarfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1600xp 1600tnl 0g 0silver neutral
```

</details>

### Step 652: `Dwarfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 653: `Dwarfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 654: `Dwarfcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 655: `Dwarfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 656: `Dwarfcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfcleric the Believer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 16/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 17(17)  Dex: 10(10)  Con: 15(15)
You have scored 1600 exp, and have 0 gold and 0 silver coins.
You need 1600 exp to level.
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

### Step 657: `Dwarfcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 658: `Dwarfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 659: `Dwarfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 660: `Dwarfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 661: `Dwarfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 662: `Dwarfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 663: `Dwarfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 664: `Dwarfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 665: `Dwarfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 666: `Dwarfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 667: `Dwarfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 668: `Dwarfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 669: `Dwarfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 670: `Dwarfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 671: `Dwarfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 672: `Dwarfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 673: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 391, port 391.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 674: `Harnessimp: transfer Dwarfcleric 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Dwarfcleric

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 675: `Dwarfcleric: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 676: `Dwarfcleric: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Dwarfcleric

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 677: `Dwarfcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 678: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 689, port 689.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 679: `login Dwarfcleric`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Dwarfcleric: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Dwarfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 679.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 680: `Dwarfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 681: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 780, port 780.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 682: `Dwarfcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfcleric the Believer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 16/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 17(17)  Dex: 10(10)  Con: 15(15)
You have scored 1600 exp, and have 0 gold and 0 silver coins.
You need 1600 exp to level.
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

### Step 683: `Dwarfcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 684: `Dwarfcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue flail

<<20>>
```

</details>

### Step 685: `Dwarfcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail               40%      mace                 1%
          polearm              1%      spear                1%
          sword                1%      whip                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 686: `Dwarfcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 687: `Dwarfcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        weaponsmaster
benedictions
Creation points: 52

<<20>>
```

</details>

### Step 688: `Dwarfcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 689: `Dwarfcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1600 experience (1600 exp to level).

<<20>>
```

</details>

### Step 690: `Dwarfcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (7 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail               40%
mace                 1%  polearm              1%  spear                1%
sword                1%  whip                 1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 691: `Dwarfcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 692: `Dwarfcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:18:27 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:18:27 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 692.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 692.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:18:27 2023⏎LF
+The system time is Tue Nov 14 22:18:27 2023
```

### Step 693: `Dwarfcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 694: `Dwarfcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf Cle] Dwarfcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 695: `Dwarfcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfcleric                  Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 696: `Dwarfcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 697: `Dwarfcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 697.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 698: `Dwarfcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 699: `Dwarfcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 700: `Dwarfcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 701: `Dwarfcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 702: `Dwarfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 703: `Dwarfcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1600xp 1600tnl 0g 0silver neutral
```

</details>

### Step 704: `Dwarfcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1600xp 1600tnl 0g 0silver neutral
```

</details>

### Step 705: `Dwarfcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 706: `Dwarfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 707: `Dwarfcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 708: `Dwarfcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 709: `Dwarfcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfcleric the Believer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 16/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 17(17)  Dex: 10(10)  Con: 15(15)
You have scored 1600 exp, and have 0 gold and 0 silver coins.
You need 1600 exp to level.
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

### Step 710: `Dwarfcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 711: `Dwarfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 712: `Dwarfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 713: `Dwarfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 714: `Dwarfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 715: `Dwarfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 716: `Dwarfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 717: `Dwarfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 718: `Dwarfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 719: `Dwarfcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 720: `Dwarfcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 721: `Dwarfcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 722: `Dwarfcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 723: `Dwarfcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 724: `Dwarfcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 725: `Dwarfcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 726: `Dwarfcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 727: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1069, port 1069.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 728: `Harnessimp: rngseed 1107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1107.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 729: `login Giantcleric`

Passes: stock 16, port 16 (ran 16).

Telnet differs for Giantcleric: stock WILL ECHO after 'Give me a password for Giantcleric: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Giantcleric: ', WONT ECHO after ''.

#### Giantcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Giantcleric (Y/N)? New character.
Give me a password for Giantcleric:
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
parry              8     second attack      8     haggle             8
lore               6     meditation         5     peek               7
pick lock          8

Creation points: 6
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
cleric default group added
Choice (add,drop,list,help)?
polearm skill added
Choice (add,drop,list,help)?
Creation points: 52
Experience per level: 2400

Please pick a weapon from the following choices:
mace flail polearm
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Giantcleric (Y/N)? New character.
Give me a password for Giantcleric:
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
parry              8     second attack      8     haggle             8
lore               6     meditation         5     peek               7
pick lock          8

Creation points: 6
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
cleric default group added
Choice (add,drop,list,help)?
polearm skill added
Choice (add,drop,list,help)?
Creation points: 52
Experience per level: 2400

Please pick a weapon from the following choices:
mace flail polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 729.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 730: `Giantcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 731: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 100, port 100.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 732: `Giantcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantcleric the Believer, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 16(16)  Dex: 11(11)  Con: 14(14)
You have scored 2400 exp, and have 0 gold and 0 silver coins.
You need 2400 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 733: `Giantcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 734: `Giantcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a sub issue glaive

<<20>>
```

</details>

### Step 735: `Giantcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (7 lines).

<details><summary>output</summary>

```text

Level  1: flail                1%      mace                 1%
          polearm             40%      shield block         1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 736: `Giantcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: cure light           50 mana

<<20>>
```

</details>

### Step 737: `Giantcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        cleric default
attack               benedictions         creation
curative             detection            healing
maladictions         protective           transportation
weather
Creation points: 52

<<20>>
```

</details>

### Step 738: `Giantcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 739: `Giantcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 2400 experience (2400 exp to level).

<<20>>
```

</details>

### Step 740: `Giantcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
cure light           1%  flail                1%  mace                 1%
polearm             40%  shield block         1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 741: `Giantcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 742: `Giantcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:18:45 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:18:45 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 742.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 742.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:18:45 2023⏎LF
+The system time is Tue Nov 14 22:18:45 2023
```

### Step 743: `Giantcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 744: `Giantcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant Cle] Giantcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 745: `Giantcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Giantcleric                  Entrance to Mud School

<<20>>
```

</details>

### Step 746: `Giantcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 747: `Giantcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 747.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 748: `Giantcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 749: `Giantcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 750: `Giantcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 751: `Giantcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 752: `Giantcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 753: `Giantcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 2400xp 2400tnl 0g 0silver evil
```

</details>

### Step 754: `Giantcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 2400xp 2400tnl 0g 0silver evil
```

</details>

### Step 755: `Giantcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 756: `Giantcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 757: `Giantcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 758: `Giantcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 759: `Giantcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantcleric the Believer, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 16(16)  Dex: 11(11)  Con: 14(14)
You have scored 2400 exp, and have 0 gold and 0 silver coins.
You need 2400 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 760: `Giantcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 761: `Giantcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 762: `Giantcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 763: `Giantcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 764: `Giantcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 765: `Giantcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 766: `Giantcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 767: `Giantcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 768: `Giantcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 769: `Giantcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 770: `Giantcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 771: `Giantcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 772: `Giantcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 773: `Giantcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 774: `Giantcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 775: `Giantcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 776: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 373, port 373.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 777: `Harnessimp: transfer Giantcleric 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Giantcleric

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 778: `Giantcleric: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 779: `Giantcleric: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Giantcleric

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 780: `Giantcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 781: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 650, port 650.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 782: `login Giantcleric`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Giantcleric: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Giantcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 782.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 783: `Giantcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 784: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 745, port 745.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 785: `Giantcleric: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantcleric the Believer, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 16(16)  Dex: 11(11)  Con: 14(14)
You have scored 2400 exp, and have 0 gold and 0 silver coins.
You need 2400 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 786: `Giantcleric: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 787: `Giantcleric: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a sub issue glaive

<<20>>
```

</details>

### Step 788: `Giantcleric: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (7 lines).

<details><summary>output</summary>

```text

Level  1: flail                1%      mace                 1%
          polearm             40%      shield block         1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 789: `Giantcleric: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text

Level  1: cure light           50 mana

<<20>>
```

</details>

### Step 790: `Giantcleric: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (8 lines).

<details><summary>output</summary>

```text
rom basics           cleric basics        cleric default
attack               benedictions         creation
curative             detection            healing
maladictions         protective           transportation
weather
Creation points: 52

<<20>>
```

</details>

### Step 791: `Giantcleric: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 792: `Giantcleric: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 2400 experience (2400 exp to level).

<<20>>
```

</details>

### Step 793: `Giantcleric: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
cure light           1%  flail                1%  mace                 1%
polearm             40%  shield block         1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 794: `Giantcleric: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 795: `Giantcleric: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:19:12 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:19:12 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 795.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 795.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:19:12 2023⏎LF
+The system time is Tue Nov 14 22:19:12 2023
```

### Step 796: `Giantcleric: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 797: `Giantcleric: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant Cle] Giantcleric the Believer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 798: `Giantcleric: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Giantcleric                  Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 799: `Giantcleric: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 800: `Giantcleric: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 800.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 801: `Giantcleric: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 802: `Giantcleric: prompt`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 803: `Giantcleric: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 804: `Giantcleric: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 805: `Giantcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 806: `Giantcleric: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 2400xp 2400tnl 0g 0silver evil
```

</details>

### Step 807: `Giantcleric: look`

Passes: stock 2, port 2 (ran 2).

#### Giantcleric

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 2400xp 2400tnl 0g 0silver evil
```

</details>

### Step 808: `Giantcleric: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 809: `Giantcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 810: `Giantcleric: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 811: `Giantcleric: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 812: `Giantcleric: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantcleric the Believer, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: cleric
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 16(16)  Dex: 11(11)  Con: 14(14)
You have scored 2400 exp, and have 0 gold and 0 silver coins.
You need 2400 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 813: `Giantcleric: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 814: `Giantcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 815: `Giantcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 816: `Giantcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 817: `Giantcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 818: `Giantcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 819: `Giantcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 820: `Giantcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (4 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.
The rain stopped.

<<20>>
```

</details>

### Step 821: `Giantcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 822: `Giantcleric: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 823: `Giantcleric: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 824: `Giantcleric: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 825: `Giantcleric: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 826: `Giantcleric: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 827: `Giantcleric: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 828: `Giantcleric: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantcleric

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 829: `Giantcleric: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Giantcleric

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 830: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1021, port 1021.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 831: `Harnessimp: rngseed 1108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1108.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 832: `login Humthief`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Humthief: stock WILL ECHO after 'Give me a password for Humthief: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Humthief: ', WONT ECHO after ''.

#### Humthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Humthief (Y/N)? New character.
Give me a password for Humthief:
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
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Humthief (Y/N)? New character.
Give me a password for Humthief:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 832.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 833: `Humthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 834: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 835: `Humthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humthief the Pilferer, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/52 items with weight 12/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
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

### Step 836: `Humthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 837: `Humthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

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

### Step 838: `Humthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: dagger              40%      mace                 1%
          sword                1%      backstab             1%
          dodge                1%      trip                 1%
          hide                 1%      peek                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 839: `Humthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 840: `Humthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 40

<<20>>
```

</details>

### Step 841: `Humthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 842: `Humthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 843: `Humthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (7 lines).

<details><summary>output</summary>

```text
dagger              40%  mace                 1%  sword                1%
backstab             1%  dodge                1%  trip                 1%
hide                 1%  peek                 1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 844: `Humthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 845: `Humthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 3 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:19:29 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 3 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:19:29 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 845.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 845.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:19:29 2023⏎LF
+The system time is Tue Nov 14 22:19:29 2023
```

### Step 846: `Humthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 847: `Humthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human Thi] Humthief the Pilferer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 848: `Humthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Humthief                     Entrance to Mud School

<<20>>
```

</details>

### Step 849: `Humthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 850: `Humthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 850.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 851: `Humthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 852: `Humthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 853: `Humthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 854: `Humthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 855: `Humthief: look`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 856: `Humthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver neutral
```

</details>

### Step 857: `Humthief: look`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver neutral
```

</details>

### Step 858: `Humthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 859: `Humthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 860: `Humthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 861: `Humthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 862: `Humthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humthief the Pilferer, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/52 items with weight 12/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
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

### Step 863: `Humthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 864: `Humthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 865: `Humthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 866: `Humthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 867: `Humthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 868: `Humthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 869: `Humthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 870: `Humthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 871: `Humthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 872: `Humthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 873: `Humthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 874: `Humthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 875: `Humthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 876: `Humthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 877: `Humthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 878: `Humthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 879: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 397, port 397.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 880: `Harnessimp: transfer Humthief 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Humthief

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 881: `Humthief: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 882: `Humthief: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Humthief

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 883: `Humthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 884: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 804, port 804.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 885: `login Humthief`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Humthief: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Humthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 885.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 886: `Humthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 887: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 804, port 804.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 888: `Humthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humthief the Pilferer, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/52 items with weight 12/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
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

### Step 889: `Humthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 890: `Humthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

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

### Step 891: `Humthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: dagger              40%      mace                 1%
          sword                1%      backstab             1%
          dodge                1%      trip                 1%
          hide                 1%      peek                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 892: `Humthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 893: `Humthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 40

<<20>>
```

</details>

### Step 894: `Humthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 895: `Humthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 896: `Humthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (7 lines).

<details><summary>output</summary>

```text
dagger              40%  mace                 1%  sword                1%
backstab             1%  dodge                1%  trip                 1%
hide                 1%  peek                 1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 897: `Humthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 898: `Humthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 3 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:19:56 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 3 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:19:56 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 898.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 898.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:19:56 2023⏎LF
+The system time is Tue Nov 14 22:19:56 2023
```

### Step 899: `Humthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 900: `Humthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human Thi] Humthief the Pilferer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 901: `Humthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Humthief                     Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 902: `Humthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 903: `Humthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 903.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 904: `Humthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 905: `Humthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 906: `Humthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 907: `Humthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 908: `Humthief: look`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 909: `Humthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver neutral
```

</details>

### Step 910: `Humthief: look`

Passes: stock 2, port 2 (ran 2).

#### Humthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver neutral
```

</details>

### Step 911: `Humthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 912: `Humthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 913: `Humthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 914: `Humthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 915: `Humthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humthief the Pilferer, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/52 items with weight 12/132 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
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

### Step 916: `Humthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 917: `Humthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 918: `Humthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 919: `Humthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 920: `Humthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 921: `Humthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 922: `Humthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 923: `Humthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 924: `Humthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 925: `Humthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 926: `Humthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 927: `Humthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 928: `Humthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 929: `Humthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 930: `Humthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 931: `Humthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 932: `Humthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 933: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1108, port 1108.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 934: `Harnessimp: rngseed 1109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1109.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 935: `login Elfthief`

Passes: stock 16, port 16 (ran 16).

Telnet differs for Elfthief: stock WILL ECHO after 'Give me a password for Elfthief: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Elfthief: ', WONT ECHO after ''.

#### Elfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Elfthief (Y/N)? New character.
Give me a password for Elfthief:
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
thief default      40    weaponsmaster      40    beguiling          6
combat             10    creation           8     detection          6
enhancement        9     illusion           7     maladictions       9
protective         7     transportation     8     weather            8

skill              cp    skill              cp    skill              cp
axe                5     flail              6     mace               3
polearm            6     shield block       6     spear              4
sword              3     whip               5     backstab           5
dirt kicking       4     disarm             6     dodge              4
enhanced damage    5     envenom            4     hand to hand       6
kick               6     parry              6     trip               4
second attack      5     third attack       10    fast healing       6
haggle             3     lore               4     meditation         8
peek               3     pick lock          4

Creation points: 5
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
thief default group added
Choice (add,drop,list,help)?
whip skill added
Choice (add,drop,list,help)?
Creation points: 50
Experience per level: 1500

Please pick a weapon from the following choices:
sword mace dagger whip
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Elfthief (Y/N)? New character.
Give me a password for Elfthief:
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
thief default      40    weaponsmaster      40    beguiling          6
combat             10    creation           8     detection          6
enhancement        9     illusion           7     maladictions       9
protective         7     transportation     8     weather            8

skill              cp    skill              cp    skill              cp
axe                5     flail              6     mace               3
polearm            6     shield block       6     spear              4
sword              3     whip               5     backstab           5
dirt kicking       4     disarm             6     dodge              4
enhanced damage    5     envenom            4     hand to hand       6
kick               6     parry              6     trip               4
second attack      5     third attack       10    fast healing       6
haggle             3     lore               4     meditation         8
peek               3     pick lock          4

Creation points: 5
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
thief default group added
Choice (add,drop,list,help)?
whip skill added
Choice (add,drop,list,help)?
Creation points: 50
Experience per level: 1500

Please pick a weapon from the following choices:
sword mace dagger whip
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 935.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 936: `Elfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 937: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 98, port 98.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 938: `Elfthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfthief the Pilferess, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/56 items with weight 13/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 13(13)  Dex: 18(18)  Con: 11(11)
You have scored 1500 exp, and have 0 gold and 0 silver coins.
You need 1500 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are barely protected from piercing.
You are barely protected from bashing.
You are barely protected from slashing.
You are barely protected from magic.
You are demonic.

<<20>>
```

</details>

### Step 939: `Elfthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 940: `Elfthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue whip

<<20>>
```

</details>

### Step 941: `Elfthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (10 lines).

<details><summary>output</summary>

```text

Level  1: dagger               1%      mace                 1%
          sword                1%      whip                40%
          backstab             1%      dodge                1%
          trip                 1%      hide                 1%
          peek                 1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 942: `Elfthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 943: `Elfthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 50

<<20>>
```

</details>

### Step 944: `Elfthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 945: `Elfthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1500 experience (1500 exp to level).

<<20>>
```

</details>

### Step 946: `Elfthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (8 lines).

<details><summary>output</summary>

```text
dagger               1%  mace                 1%  sword                1%
whip                40%  backstab             1%  dodge                1%
trip                 1%  hide                 1%  peek                 1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 947: `Elfthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 948: `Elfthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 3 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:20:14 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 3 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:20:14 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 948.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 948.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:20:14 2023⏎LF
+The system time is Tue Nov 14 22:20:14 2023
```

### Step 949: `Elfthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 950: `Elfthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Thi] Elfthief the Pilferess
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 951: `Elfthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Elfthief                     Entrance to Mud School

<<20>>
```

</details>

### Step 952: `Elfthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 953: `Elfthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 953.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 954: `Elfthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 955: `Elfthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 956: `Elfthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 957: `Elfthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 958: `Elfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 959: `Elfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1500xp 1500tnl 0g 0silver evil
```

</details>

### Step 960: `Elfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1500xp 1500tnl 0g 0silver evil
```

</details>

### Step 961: `Elfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 962: `Elfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 963: `Elfthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 964: `Elfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 965: `Elfthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfthief the Pilferess, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/56 items with weight 13/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 13(13)  Dex: 18(18)  Con: 11(11)
You have scored 1500 exp, and have 0 gold and 0 silver coins.
You need 1500 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are barely protected from piercing.
You are barely protected from bashing.
You are barely protected from slashing.
You are barely protected from magic.
You are demonic.

<<20>>
```

</details>

### Step 966: `Elfthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 967: `Elfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 968: `Elfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 969: `Elfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 970: `Elfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 971: `Elfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 972: `Elfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 973: `Elfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 974: `Elfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 975: `Elfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 976: `Elfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 977: `Elfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 978: `Elfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 979: `Elfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 980: `Elfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 981: `Elfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 982: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 397, port 397.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 983: `Harnessimp: transfer Elfthief 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Elfthief

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 984: `Elfthief: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 985: `Elfthief: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Elfthief

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 986: `Elfthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 987: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 807, port 807.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 988: `login Elfthief`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Elfthief: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Elfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 988.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 989: `Elfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 990: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 807, port 807.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 991: `Elfthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfthief the Pilferess, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/56 items with weight 13/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 13(13)  Dex: 18(18)  Con: 11(11)
You have scored 1500 exp, and have 0 gold and 0 silver coins.
You need 1500 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are barely protected from piercing.
You are barely protected from bashing.
You are barely protected from slashing.
You are barely protected from magic.
You are demonic.

<<20>>
```

</details>

### Step 992: `Elfthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 993: `Elfthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue whip

<<20>>
```

</details>

### Step 994: `Elfthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (10 lines).

<details><summary>output</summary>

```text

Level  1: dagger               1%      mace                 1%
          sword                1%      whip                40%
          backstab             1%      dodge                1%
          trip                 1%      hide                 1%
          peek                 1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 995: `Elfthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 996: `Elfthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 50

<<20>>
```

</details>

### Step 997: `Elfthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 998: `Elfthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1500 experience (1500 exp to level).

<<20>>
```

</details>

### Step 999: `Elfthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (8 lines).

<details><summary>output</summary>

```text
dagger               1%  mace                 1%  sword                1%
whip                40%  backstab             1%  dodge                1%
trip                 1%  hide                 1%  peek                 1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1000: `Elfthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1001: `Elfthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 4 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:20:41 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 4 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:20:41 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1001.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1001.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:20:41 2023⏎LF
+The system time is Tue Nov 14 22:20:41 2023
```

### Step 1002: `Elfthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 1003: `Elfthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  Thi] Elfthief the Pilferess
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1004: `Elfthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Elfthief                     Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 1005: `Elfthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 1006: `Elfthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1006.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1007: `Elfthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1008: `Elfthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1009: `Elfthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1010: `Elfthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1011: `Elfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 1012: `Elfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1500xp 1500tnl 0g 0silver evil
```

</details>

### Step 1013: `Elfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Elfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1500xp 1500tnl 0g 0silver evil
```

</details>

### Step 1014: `Elfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1015: `Elfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1016: `Elfthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1017: `Elfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1018: `Elfthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfthief the Pilferess, level 1, 17 years old (0 hours).
Race: elf  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/56 items with weight 13/132 pounds.
Str: 12(12)  Int: 14(14)  Wis: 13(13)  Dex: 18(18)  Con: 11(11)
You have scored 1500 exp, and have 0 gold and 0 silver coins.
You need 1500 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are barely protected from piercing.
You are barely protected from bashing.
You are barely protected from slashing.
You are barely protected from magic.
You are demonic.

<<20>>
```

</details>

### Step 1019: `Elfthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1020: `Elfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1021: `Elfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1022: `Elfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1023: `Elfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1024: `Elfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1025: `Elfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1026: `Elfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1027: `Elfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1028: `Elfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1029: `Elfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1030: `Elfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1031: `Elfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1032: `Elfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1033: `Elfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1034: `Elfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1035: `Elfthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1036: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1091, port 1091.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1037: `Harnessimp: rngseed 1110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1110.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1038: `login Dwarfthief`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Dwarfthief: stock WILL ECHO after 'Give me a password for Dwarfthief: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Dwarfthief: ', WONT ECHO after ''.

#### Dwarfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Dwarfthief (Y/N)? New character.
Give me a password for Dwarfthief:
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
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Dwarfthief (Y/N)? New character.
Give me a password for Dwarfthief:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1038.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1039: `Dwarfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1040: `Harnessimp: rngstat`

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

### Step 1041: `Dwarfthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfthief the Pilferer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 14(14)  Dex: 13(13)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1042: `Dwarfthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1043: `Dwarfthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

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

### Step 1044: `Dwarfthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: dagger               1%      mace                 1%
          sword               40%      backstab             1%
          dodge                1%      trip                 1%
          hide                 1%      peek                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 1045: `Dwarfthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1046: `Dwarfthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 48

<<20>>
```

</details>

### Step 1047: `Dwarfthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1048: `Dwarfthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1750 experience (1750 exp to level).

<<20>>
```

</details>

### Step 1049: `Dwarfthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (7 lines).

<details><summary>output</summary>

```text
dagger               1%  mace                 1%  sword               40%
backstab             1%  dodge                1%  trip                 1%
hide                 1%  peek                 1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1050: `Dwarfthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1051: `Dwarfthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 4 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:20:58 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 4 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:20:58 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1051.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1051.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:20:58 2023⏎LF
+The system time is Tue Nov 14 22:20:58 2023
```

### Step 1052: `Dwarfthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 1053: `Dwarfthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf Thi] Dwarfthief the Pilferer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1054: `Dwarfthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfthief                   Entrance to Mud School

<<20>>
```

</details>

### Step 1055: `Dwarfthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 1056: `Dwarfthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1056.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1057: `Dwarfthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1058: `Dwarfthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1059: `Dwarfthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1060: `Dwarfthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1061: `Dwarfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 1062: `Dwarfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver good
```

</details>

### Step 1063: `Dwarfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver good
```

</details>

### Step 1064: `Dwarfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1065: `Dwarfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1066: `Dwarfthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1067: `Dwarfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1068: `Dwarfthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfthief the Pilferer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 14(14)  Dex: 13(13)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1069: `Dwarfthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1070: `Dwarfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1071: `Dwarfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1072: `Dwarfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1073: `Dwarfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1074: `Dwarfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1075: `Dwarfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1076: `Dwarfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1077: `Dwarfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1078: `Dwarfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1079: `Dwarfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1080: `Dwarfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1081: `Dwarfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1082: `Dwarfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1083: `Dwarfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1084: `Dwarfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1085: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 510, port 510.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1086: `Harnessimp: transfer Dwarfthief 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Dwarfthief

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 1087: `Dwarfthief: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 1088: `Dwarfthief: wait_out`

Passes: stock 45 (prompt), port 45 (prompt) (ran 45).

#### Dwarfthief

Same on both (5 lines).

<details><summary>output</summary>

```text

The day has begun.
The clouds disappear.

<<20>>
```

</details>

### Step 1089: `Dwarfthief: wait_out`

Passes: stock 4 (prompt), port 4 (prompt) (ran 4).

#### Dwarfthief

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1090: `Dwarfthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1091: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 811, port 811.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1092: `login Dwarfthief`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Dwarfthief: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Dwarfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1092.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1093: `Dwarfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1094: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 811, port 811.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1095: `Dwarfthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfthief the Pilferer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 14(14)  Dex: 13(13)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1096: `Dwarfthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1097: `Dwarfthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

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

### Step 1098: `Dwarfthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (9 lines).

<details><summary>output</summary>

```text

Level  1: dagger               1%      mace                 1%
          sword               40%      backstab             1%
          dodge                1%      trip                 1%
          hide                 1%      peek                 1%
          scrolls              1%      staves               1%
          wands                1%      recall              50%

<<20>>
```

</details>

### Step 1099: `Dwarfthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1100: `Dwarfthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 48

<<20>>
```

</details>

### Step 1101: `Dwarfthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1102: `Dwarfthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1750 experience (1750 exp to level).

<<20>>
```

</details>

### Step 1103: `Dwarfthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (7 lines).

<details><summary>output</summary>

```text
dagger               1%  mace                 1%  sword               40%
backstab             1%  dodge                1%  trip                 1%
hide                 1%  peek                 1%  scrolls              1%
staves               1%  wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1104: `Dwarfthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1105: `Dwarfthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 5 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:21:26 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 5 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:21:26 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1105.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1105.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:21:26 2023⏎LF
+The system time is Tue Nov 14 22:21:26 2023
```

### Step 1106: `Dwarfthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

<<20>>
```

</details>

### Step 1107: `Dwarfthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf Thi] Dwarfthief the Pilferer
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1108: `Dwarfthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfthief                   Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 1109: `Dwarfthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 1110: `Dwarfthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1110.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1111: `Dwarfthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1112: `Dwarfthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1113: `Dwarfthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1114: `Dwarfthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1115: `Dwarfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 1116: `Dwarfthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver good
```

</details>

### Step 1117: `Dwarfthief: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver good
```

</details>

### Step 1118: `Dwarfthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1119: `Dwarfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1120: `Dwarfthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1121: `Dwarfthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1122: `Dwarfthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfthief the Pilferer, level 1, 17 years old (0 hours).
Race: dwarf  Sex: male  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/142 pounds.
Str: 14(14)  Int: 12(12)  Wis: 14(14)  Dex: 13(13)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1123: `Dwarfthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1124: `Dwarfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1125: `Dwarfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1126: `Dwarfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1127: `Dwarfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1128: `Dwarfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1129: `Dwarfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1130: `Dwarfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1131: `Dwarfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1132: `Dwarfthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1133: `Dwarfthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1134: `Dwarfthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1135: `Dwarfthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1136: `Dwarfthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1137: `Dwarfthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1138: `Dwarfthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1139: `Dwarfthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1140: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1103, port 1103.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1141: `Harnessimp: rngseed 1111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1111.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1142: `login Giantthief`

Passes: stock 16, port 16 (ran 16).

Telnet differs for Giantthief: stock WILL ECHO after 'Give me a password for Giantthief: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Giantthief: ', WONT ECHO after ''.

#### Giantthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Giantthief (Y/N)? New character.
Give me a password for Giantthief:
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
thief default      40    weaponsmaster      40    beguiling          6
combat             10    creation           8     detection          6
enhancement        9     illusion           7     maladictions       9
protective         7     transportation     8     weather            8

skill              cp    skill              cp    skill              cp
axe                5     flail              6     mace               3
polearm            6     shield block       6     spear              4
sword              3     whip               5     backstab           5
dirt kicking       4     disarm             6     dodge              4
enhanced damage    5     envenom            4     hand to hand       6
kick               6     parry              6     trip               4
second attack      5     third attack       10    haggle             3
hide               4     lore               4     meditation         8
peek               3     pick lock          4     sneak              4

Creation points: 6
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
axe skill added
Choice (add,drop,list,help)?
thief default group added
Choice (add,drop,list,help)?
Creation points: 51
Experience per level: 2325

Please pick a weapon from the following choices:
sword mace dagger axe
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Giantthief (Y/N)? New character.
Give me a password for Giantthief:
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
thief default      40    weaponsmaster      40    beguiling          6
combat             10    creation           8     detection          6
enhancement        9     illusion           7     maladictions       9
protective         7     transportation     8     weather            8

skill              cp    skill              cp    skill              cp
axe                5     flail              6     mace               3
polearm            6     shield block       6     spear              4
sword              3     whip               5     backstab           5
dirt kicking       4     disarm             6     dodge              4
enhanced damage    5     envenom            4     hand to hand       6
kick               6     parry              6     trip               4
second attack      5     third attack       10    haggle             3
hide               4     lore               4     meditation         8
peek               3     pick lock          4     sneak              4

Creation points: 6
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
axe skill added
Choice (add,drop,list,help)?
thief default group added
Choice (add,drop,list,help)?
Creation points: 51
Experience per level: 2325

Please pick a weapon from the following choices:
sword mace dagger axe
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1142.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1143: `Giantthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1144: `Harnessimp: rngstat`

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

### Step 1145: `Giantthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantthief the Pilferess, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/48 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 13(13)  Dex: 14(14)  Con: 14(14)
You have scored 2325 exp, and have 0 gold and 0 silver coins.
You need 2325 exp to level.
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

### Step 1146: `Giantthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1147: `Giantthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue axe

<<20>>
```

</details>

### Step 1148: `Giantthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (10 lines).

<details><summary>output</summary>

```text

Level  1: axe                 40%      dagger               1%
          mace                 1%      sword                1%
          backstab             1%      dodge                1%
          trip                 1%      hide                 1%
          peek                 1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1149: `Giantthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1150: `Giantthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 51

<<20>>
```

</details>

### Step 1151: `Giantthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1152: `Giantthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 2325 experience (2325 exp to level).

<<20>>
```

</details>

### Step 1153: `Giantthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (8 lines).

<details><summary>output</summary>

```text
axe                 40%  dagger               1%  mace                 1%
sword                1%  backstab             1%  dodge                1%
trip                 1%  hide                 1%  peek                 1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1154: `Giantthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1155: `Giantthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 5 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:21:43 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 5 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:21:43 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1155.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1155.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:21:43 2023⏎LF
+The system time is Tue Nov 14 22:21:43 2023
```

### Step 1156: `Giantthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 1157: `Giantthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant Thi] Giantthief the Pilferess
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1158: `Giantthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Giantthief                   Entrance to Mud School

<<20>>
```

</details>

### Step 1159: `Giantthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 1160: `Giantthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1160.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1161: `Giantthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1162: `Giantthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1163: `Giantthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1164: `Giantthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1165: `Giantthief: look`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 1166: `Giantthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 2325xp 2325tnl 0g 0silver neutral
```

</details>

### Step 1167: `Giantthief: look`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 2325xp 2325tnl 0g 0silver neutral
```

</details>

### Step 1168: `Giantthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1169: `Giantthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1170: `Giantthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1171: `Giantthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1172: `Giantthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantthief the Pilferess, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/48 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 13(13)  Dex: 14(14)  Con: 14(14)
You have scored 2325 exp, and have 0 gold and 0 silver coins.
You need 2325 exp to level.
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

### Step 1173: `Giantthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1174: `Giantthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1175: `Giantthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1176: `Giantthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1177: `Giantthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1178: `Giantthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1179: `Giantthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1180: `Giantthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1181: `Giantthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1182: `Giantthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1183: `Giantthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1184: `Giantthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1185: `Giantthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1186: `Giantthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1187: `Giantthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1188: `Giantthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1189: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 397, port 397.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1190: `Harnessimp: transfer Giantthief 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Giantthief

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 1191: `Giantthief: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 1192: `Giantthief: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Giantthief

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1193: `Giantthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1194: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 697, port 697.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1195: `login Giantthief`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Giantthief: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Giantthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1195.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1196: `Giantthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1197: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 799, port 799.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1198: `Giantthief: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantthief the Pilferess, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/48 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 13(13)  Dex: 14(14)  Con: 14(14)
You have scored 2325 exp, and have 0 gold and 0 silver coins.
You need 2325 exp to level.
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

### Step 1199: `Giantthief: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1200: `Giantthief: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue axe

<<20>>
```

</details>

### Step 1201: `Giantthief: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (10 lines).

<details><summary>output</summary>

```text

Level  1: axe                 40%      dagger               1%
          mace                 1%      sword                1%
          backstab             1%      dodge                1%
          trip                 1%      hide                 1%
          peek                 1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1202: `Giantthief: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1203: `Giantthief: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           thief basics         thief default
Creation points: 51

<<20>>
```

</details>

### Step 1204: `Giantthief: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1205: `Giantthief: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 2325 experience (2325 exp to level).

<<20>>
```

</details>

### Step 1206: `Giantthief: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (8 lines).

<details><summary>output</summary>

```text
axe                 40%  dagger               1%  mace                 1%
sword                1%  backstab             1%  dodge                1%
trip                 1%  hide                 1%  peek                 1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1207: `Giantthief: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1208: `Giantthief: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 5 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:22:11 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 5 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:22:11 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1208.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1208.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:22:11 2023⏎LF
+The system time is Tue Nov 14 22:22:11 2023
```

### Step 1209: `Giantthief: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

<<20>>
```

</details>

### Step 1210: `Giantthief: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant Thi] Giantthief the Pilferess
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1211: `Giantthief: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Giantthief                   Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 1212: `Giantthief: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 1213: `Giantthief: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1213.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1214: `Giantthief: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1215: `Giantthief: prompt`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1216: `Giantthief: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1217: `Giantthief: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1218: `Giantthief: look`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 1219: `Giantthief: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 2325xp 2325tnl 0g 0silver neutral
```

</details>

### Step 1220: `Giantthief: look`

Passes: stock 2, port 2 (ran 2).

#### Giantthief

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 2325xp 2325tnl 0g 0silver neutral
```

</details>

### Step 1221: `Giantthief: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1222: `Giantthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1223: `Giantthief: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1224: `Giantthief: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1225: `Giantthief: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantthief the Pilferess, level 1, 17 years old (0 hours).
Race: giant  Sex: female  Class: thief
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/48 items with weight 16/167 pounds.
Str: 16(16)  Int: 11(11)  Wis: 13(13)  Dex: 14(14)  Con: 14(14)
You have scored 2325 exp, and have 0 gold and 0 silver coins.
You need 2325 exp to level.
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

### Step 1226: `Giantthief: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1227: `Giantthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1228: `Giantthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1229: `Giantthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1230: `Giantthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1231: `Giantthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1232: `Giantthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1233: `Giantthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1234: `Giantthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1235: `Giantthief: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1236: `Giantthief: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1237: `Giantthief: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1238: `Giantthief: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1239: `Giantthief: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (4 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.
The sun rises in the east.

<<20>>
```

</details>

### Step 1240: `Giantthief: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1241: `Giantthief: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantthief

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1242: `Giantthief: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Giantthief

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1243: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1102, port 1102.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1244: `Harnessimp: rngseed 1112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1112.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1245: `login Humwarrior`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Humwarrior: stock WILL ECHO after 'Give me a password for Humwarrior: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Humwarrior: ', WONT ECHO after ''.

#### Humwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Humwarrior (Y/N)? New character.
Give me a password for Humwarrior:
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Humwarrior (Y/N)? New character.
Give me a password for Humwarrior:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1245.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1246: `Humwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1247: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 90, port 90.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1248: `Humwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: warrior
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
You are saintly.

<<20>>
```

</details>

### Step 1249: `Humwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1250: `Humwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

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

### Step 1251: `Humwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (12 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      shield block         1%
          spear                1%      sword               40%
          whip                 1%      bash                 1%
          enhanced damage      1%      parry                1%
          rescue               1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1252: `Humwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1253: `Humwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       warrior default
weaponsmaster
Creation points: 40

<<20>>
```

</details>

### Step 1254: `Humwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1255: `Humwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 1256: `Humwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (9 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword               40%  whip                 1%
bash                 1%  enhanced damage      1%  parry                1%
rescue               1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1257: `Humwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1258: `Humwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:22:27 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:22:27 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1258.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1258.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:22:27 2023⏎LF
+The system time is Tue Nov 14 22:22:27 2023
```

### Step 1259: `Humwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 1260: `Humwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Humwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1261: `Humwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Humwarrior                   Entrance to Mud School

<<20>>
```

</details>

### Step 1262: `Humwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 1263: `Humwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1263.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1264: `Humwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1265: `Humwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1266: `Humwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1267: `Humwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1268: `Humwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 1269: `Humwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 1270: `Humwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 1271: `Humwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1272: `Humwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1273: `Humwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1274: `Humwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1275: `Humwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: warrior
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
You are saintly.

<<20>>
```

</details>

### Step 1276: `Humwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1277: `Humwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1278: `Humwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1279: `Humwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1280: `Humwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1281: `Humwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1282: `Humwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1283: `Humwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1284: `Humwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1285: `Humwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1286: `Humwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1287: `Humwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1288: `Humwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1289: `Humwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1290: `Humwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1291: `Humwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1292: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 386, port 386.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1293: `Harnessimp: transfer Humwarrior 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Humwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 1294: `Humwarrior: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 1295: `Humwarrior: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Humwarrior

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1296: `Humwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1297: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 672, port 672.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1298: `login Humwarrior`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Humwarrior: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Humwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1298.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1299: `Humwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1300: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 774, port 774.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1301: `Humwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: warrior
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
You are saintly.

<<20>>
```

</details>

### Step 1302: `Humwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1303: `Humwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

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

### Step 1304: `Humwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (12 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      shield block         1%
          spear                1%      sword               40%
          whip                 1%      bash                 1%
          enhanced damage      1%      parry                1%
          rescue               1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1305: `Humwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1306: `Humwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       warrior default
weaponsmaster
Creation points: 40

<<20>>
```

</details>

### Step 1307: `Humwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1308: `Humwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1000 experience (1000 exp to level).

<<20>>
```

</details>

### Step 1309: `Humwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (9 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword               40%  whip                 1%
bash                 1%  enhanced damage      1%  parry                1%
rescue               1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1310: `Humwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1311: `Humwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:22:55 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:22:55 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1311.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1311.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:22:55 2023⏎LF
+The system time is Tue Nov 14 22:22:55 2023
```

### Step 1312: `Humwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

<<20>>
```

</details>

### Step 1313: `Humwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Humwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1314: `Humwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Humwarrior                   Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 1315: `Humwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 1316: `Humwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1316.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1317: `Humwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1318: `Humwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1319: `Humwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1320: `Humwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1321: `Humwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 1322: `Humwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 1323: `Humwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Humwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1000xp 1000tnl 0g 0silver good
```

</details>

### Step 1324: `Humwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1325: `Humwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1326: `Humwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1327: `Humwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1328: `Humwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Humwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: human  Sex: female  Class: warrior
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
You are saintly.

<<20>>
```

</details>

### Step 1329: `Humwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1330: `Humwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1331: `Humwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1332: `Humwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1333: `Humwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1334: `Humwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1335: `Humwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1336: `Humwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1337: `Humwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1338: `Humwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1339: `Humwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1340: `Humwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1341: `Humwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1342: `Humwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1343: `Humwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1344: `Humwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Humwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1345: `Humwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Humwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1346: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1059, port 1059.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1347: `Harnessimp: rngseed 1113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1113.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1348: `login Elfwarrior`

Passes: stock 16, port 16 (ran 16).

Telnet differs for Elfwarrior: stock WILL ECHO after 'Give me a password for Elfwarrior: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Elfwarrior: ', WONT ECHO after ''.

#### Elfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Elfwarrior (Y/N)? New character.
Give me a password for Elfwarrior:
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
warrior default    40    weaponsmaster      20    attack             8
benedictions       8     combat             9     creation           8
curative           8     enhancement        9     harmful            6
healing            6     maladictions       9     protective         8
transportation     9     weather            8

skill              cp    skill              cp    skill              cp
axe                4     dagger             2     flail              4
mace               3     polearm            4     shield block       2
spear              3     whip               4     bash               4
berserk            5     dirt kicking       4     disarm             4
dodge              6     enhanced damage    3     hand to hand       4
kick               3     parry              4     rescue             4
trip               8     third attack       4     fast healing       4
haggle             6     lore               8     meditation         8
peek               6     pick lock          8

Creation points: 5
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
axe skill added
Choice (add,drop,list,help)?
warrior default group added
Choice (add,drop,list,help)?
Creation points: 49
Experience per level: 1740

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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Elfwarrior (Y/N)? New character.
Give me a password for Elfwarrior:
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
warrior default    40    weaponsmaster      20    attack             8
benedictions       8     combat             9     creation           8
curative           8     enhancement        9     harmful            6
healing            6     maladictions       9     protective         8
transportation     9     weather            8

skill              cp    skill              cp    skill              cp
axe                4     dagger             2     flail              4
mace               3     polearm            4     shield block       2
spear              3     whip               4     bash               4
berserk            5     dirt kicking       4     disarm             4
dodge              6     enhanced damage    3     hand to hand       4
kick               3     parry              4     rescue             4
trip               8     third attack       4     fast healing       4
haggle             6     lore               8     meditation         8
peek               6     pick lock          8

Creation points: 5
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
axe skill added
Choice (add,drop,list,help)?
warrior default group added
Choice (add,drop,list,help)?
Creation points: 49
Experience per level: 1740

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1348.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1349: `Elfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1350: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 100, port 100.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1351: `Elfwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/152 pounds.
Str: 15(15)  Int: 14(14)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1740 exp, and have 0 gold and 0 silver coins.
You need 1740 exp to level.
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

### Step 1352: `Elfwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1353: `Elfwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue axe

<<20>>
```

</details>

### Step 1354: `Elfwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (12 lines).

<details><summary>output</summary>

```text

Level  1: axe                 40%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      shield block         1%
          spear                1%      sword                1%
          whip                 1%      bash                 1%
          enhanced damage      1%      parry                1%
          rescue               1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1355: `Elfwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1356: `Elfwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       warrior default
weaponsmaster
Creation points: 49

<<20>>
```

</details>

### Step 1357: `Elfwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1358: `Elfwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1740 experience (1740 exp to level).

<<20>>
```

</details>

### Step 1359: `Elfwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (9 lines).

<details><summary>output</summary>

```text
axe                 40%  dagger               1%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword                1%  whip                 1%
bash                 1%  enhanced damage      1%  parry                1%
rescue               1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1360: `Elfwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1361: `Elfwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:23:12 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:23:12 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1361.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1361.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:23:12 2023⏎LF
+The system time is Tue Nov 14 22:23:12 2023
```

### Step 1362: `Elfwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 1363: `Elfwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  War] Elfwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1364: `Elfwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Elfwarrior                   Entrance to Mud School

<<20>>
```

</details>

### Step 1365: `Elfwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 1366: `Elfwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1366.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1367: `Elfwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1368: `Elfwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1369: `Elfwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1370: `Elfwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1371: `Elfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 1372: `Elfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1740xp 1740tnl 0g 0silver neutral
```

</details>

### Step 1373: `Elfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1740xp 1740tnl 0g 0silver neutral
```

</details>

### Step 1374: `Elfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1375: `Elfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1376: `Elfwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1377: `Elfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1378: `Elfwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/152 pounds.
Str: 15(15)  Int: 14(14)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1740 exp, and have 0 gold and 0 silver coins.
You need 1740 exp to level.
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

### Step 1379: `Elfwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1380: `Elfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1381: `Elfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1382: `Elfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1383: `Elfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1384: `Elfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1385: `Elfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1386: `Elfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1387: `Elfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1388: `Elfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1389: `Elfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1390: `Elfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1391: `Elfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1392: `Elfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1393: `Elfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1394: `Elfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1395: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 398, port 398.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1396: `Harnessimp: transfer Elfwarrior 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Elfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 1397: `Elfwarrior: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 1398: `Elfwarrior: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Elfwarrior

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1399: `Elfwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1400: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 696, port 696.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1401: `login Elfwarrior`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Elfwarrior: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Elfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1401.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1402: `Elfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1403: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 797, port 797.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1404: `Elfwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/152 pounds.
Str: 15(15)  Int: 14(14)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1740 exp, and have 0 gold and 0 silver coins.
You need 1740 exp to level.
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

### Step 1405: `Elfwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1406: `Elfwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue axe

<<20>>
```

</details>

### Step 1407: `Elfwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (12 lines).

<details><summary>output</summary>

```text

Level  1: axe                 40%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      shield block         1%
          spear                1%      sword                1%
          whip                 1%      bash                 1%
          enhanced damage      1%      parry                1%
          rescue               1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1408: `Elfwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1409: `Elfwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       warrior default
weaponsmaster
Creation points: 49

<<20>>
```

</details>

### Step 1410: `Elfwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1411: `Elfwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1740 experience (1740 exp to level).

<<20>>
```

</details>

### Step 1412: `Elfwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (9 lines).

<details><summary>output</summary>

```text
axe                 40%  dagger               1%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword                1%  whip                 1%
bash                 1%  enhanced damage      1%  parry                1%
rescue               1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1413: `Elfwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1414: `Elfwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 7 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:23:40 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 7 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:23:40 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1414.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1414.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:23:40 2023⏎LF
+The system time is Tue Nov 14 22:23:40 2023
```

### Step 1415: `Elfwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

<<20>>
```

</details>

### Step 1416: `Elfwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1   Elf  War] Elfwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1417: `Elfwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Elfwarrior                   Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 1418: `Elfwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 1419: `Elfwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1419.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1420: `Elfwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1421: `Elfwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1422: `Elfwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1423: `Elfwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1424: `Elfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 1425: `Elfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1740xp 1740tnl 0g 0silver neutral
```

</details>

### Step 1426: `Elfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Elfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1740xp 1740tnl 0g 0silver neutral
```

</details>

### Step 1427: `Elfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1428: `Elfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1429: `Elfwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1430: `Elfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1431: `Elfwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Elfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: elf  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/50 items with weight 16/152 pounds.
Str: 15(15)  Int: 14(14)  Wis: 13(13)  Dex: 15(15)  Con: 11(11)
You have scored 1740 exp, and have 0 gold and 0 silver coins.
You need 1740 exp to level.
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

### Step 1432: `Elfwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1433: `Elfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1434: `Elfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1435: `Elfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1436: `Elfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1437: `Elfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1438: `Elfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1439: `Elfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1440: `Elfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1441: `Elfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1442: `Elfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1443: `Elfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1444: `Elfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1445: `Elfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1446: `Elfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1447: `Elfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Elfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1448: `Elfwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Elfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1449: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1087, port 1087.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1450: `Harnessimp: rngseed 1114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1114.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1451: `login Dwarfwarrior`

Passes: stock 33, port 33 (ran 33).

Telnet differs for Dwarfwarrior: stock WILL ECHO after 'Give me a password for Dwarfwarrior: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Dwarfwarrior: ', WONT ECHO after ''.

#### Dwarfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Dwarfwarrior (Y/N)? New character.
Give me a password for Dwarfwarrior:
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
warrior default    40    weaponsmaster      20    attack             8
benedictions       8     combat             9     creation           8
curative           8     enhancement        9     harmful            6
healing            6     maladictions       9     protective         8
transportation     9     weather            8

skill              cp    skill              cp    skill              cp
axe                4     dagger             2     flail              4
mace               3     polearm            4     shield block       2
spear              3     whip               4     bash               4
dirt kicking       4     disarm             4     dodge              6
enhanced damage    3     hand to hand       4     kick               3
parry              4     rescue             4     trip               8
third attack       4     fast healing       4     haggle             6
hide               6     lore               8     meditation         8
peek               6     pick lock          8     sneak              6

Creation points: 8
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
You didn't pick anything.

group              cp    group              cp    group              cp
warrior default    40    weaponsmaster      20    attack             8
benedictions       8     combat             9     creation           8
curative           8     enhancement        9     harmful            6
healing            6     maladictions       9     protective         8
transportation     9     weather            8

skill              cp    skill              cp    skill              cp
axe                4     dagger             2     flail              4
mace               3     polearm            4     shield block       2
spear              3     whip               4     bash               4
dirt kicking       4     disarm             4     dodge              6
enhanced damage    3     hand to hand       4     kick               3
parry              4     rescue             4     trip               8
third attack       4     fast healing       4     haggle             6
hide               6     lore               8     meditation         8
peek               6     pick lock          8     sneak              6

Creation points: 8
Experience per level: 1000
Choice (add,drop,list,help)?
The ROM skill system allows you to fully customize your new character, making
him or her skilled in the skills you choose.  But beware, the skills you pick
at character creation are the only skills you will ever learn.  Skills are
paid for with creation points, and the more creation points you have, the
harder it is to gain a level.  Furthermore, higher-cost skills are harder to
practice.

Skill groups are like package deals for characters -- sets of skills or spells
that are closely related, and hence can be learned as a unit.  There is a
default skill group for each class, which can be selected for a balanced
selection of skills at a somewhat reduced cost.

The experience breakdown is as follows:
points   exp/level     points   exp/level
40        1000         90        6000
50        1500         100       8000
60	  2000         110      12000
70        3000         120      16000
80        4000         130      24000
The table continues in a similar manner for higher point totals.
Choice (add,drop,list,help)?
axe                  dagger               flail
mace                 polearm              spear
sword                whip
Choice (add,drop,list,help)?
The bash skill is a warrior talent, a brute-force attack designed to knock
your foe to his knees.  Its success depends on many factors, including the
bash rating, your weight, and the size of your opponent.  Bashing a dragon
is not generally a wise idea.
Choice (add,drop,list,help)?
Choices are: list,learned,premise,add,drop,info,help, and done.
Choice (add,drop,list,help)?
weaponsmaster group added
Choice (add,drop,list,help)?
lore skill added
Choice (add,drop,list,help)?
Skill dropped.
Choice (add,drop,list,help)?
You haven't bought any such skill or group.
Choice (add,drop,list,help)?
No skills or groups by that name...
Choice (add,drop,list,help)?
You already know that group!
Choice (add,drop,list,help)?
You must take at least 48 points of skills and groups
group              cp    group              cp    group              cp
 weaponsmaster      20

skill              cp    skill              cp    skill              cp

Creation points: 28
Experience per level: 1000
Choice (add,drop,list,help)?
enhanced damage skill added
Choice (add,drop,list,help)?
third attack skill added
Choice (add,drop,list,help)?
trip skill added
Choice (add,drop,list,help)?
hide skill added
Choice (add,drop,list,help)?
dodge skill added
Choice (add,drop,list,help)?
Creation points: 55
Experience per level: 1750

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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Dwarfwarrior (Y/N)? New character.
Give me a password for Dwarfwarrior:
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
warrior default    40    weaponsmaster      20    attack             8
benedictions       8     combat             9     creation           8
curative           8     enhancement        9     harmful            6
healing            6     maladictions       9     protective         8
transportation     9     weather            8

skill              cp    skill              cp    skill              cp
axe                4     dagger             2     flail              4
mace               3     polearm            4     shield block       2
spear              3     whip               4     bash               4
dirt kicking       4     disarm             4     dodge              6
enhanced damage    3     hand to hand       4     kick               3
parry              4     rescue             4     trip               8
third attack       4     fast healing       4     haggle             6
hide               6     lore               8     meditation         8
peek               6     pick lock          8     sneak              6

Creation points: 8
Experience per level: 1000
You already have the following skills:
No skills found.
Choice (add,drop,list,help)?
You didn't pick anything.

group              cp    group              cp    group              cp
warrior default    40    weaponsmaster      20    attack             8
benedictions       8     combat             9     creation           8
curative           8     enhancement        9     harmful            6
healing            6     maladictions       9     protective         8
transportation     9     weather            8

skill              cp    skill              cp    skill              cp
axe                4     dagger             2     flail              4
mace               3     polearm            4     shield block       2
spear              3     whip               4     bash               4
dirt kicking       4     disarm             4     dodge              6
enhanced damage    3     hand to hand       4     kick               3
parry              4     rescue             4     trip               8
third attack       4     fast healing       4     haggle             6
hide               6     lore               8     meditation         8
peek               6     pick lock          8     sneak              6

Creation points: 8
Experience per level: 1000
Choice (add,drop,list,help)?
The ROM skill system allows you to fully customize your new character, making
him or her skilled in the skills you choose.  But beware, the skills you pick
at character creation are the only skills you will ever learn.  Skills are
paid for with creation points, and the more creation points you have, the
harder it is to gain a level.  Furthermore, higher-cost skills are harder to
practice.

Skill groups are like package deals for characters -- sets of skills or spells
that are closely related, and hence can be learned as a unit.  There is a
default skill group for each class, which can be selected for a balanced
selection of skills at a somewhat reduced cost.

The experience breakdown is as follows:
points   exp/level     points   exp/level
40        1000         90        6000
50        1500         100       8000
60	  2000         110      12000
70        3000         120      16000
80        4000         130      24000
The table continues in a similar manner for higher point totals.
Choice (add,drop,list,help)?
axe                  dagger               flail
mace                 polearm              spear
sword                whip
Choice (add,drop,list,help)?
The bash skill is a warrior talent, a brute-force attack designed to knock
your foe to his knees.  Its success depends on many factors, including the
bash rating, your weight, and the size of your opponent.  Bashing a dragon
is not generally a wise idea.
Choice (add,drop,list,help)?
Choices are: list,learned,premise,add,drop,info,help, and done.
Choice (add,drop,list,help)?
weaponsmaster group added
Choice (add,drop,list,help)?
lore skill added
Choice (add,drop,list,help)?
Skill dropped.
Choice (add,drop,list,help)?
You haven't bought any such skill or group.
Choice (add,drop,list,help)?
No skills or groups by that name...
Choice (add,drop,list,help)?
You already know that group!
Choice (add,drop,list,help)?
You must take at least 48 points of skills and groups
group              cp    group              cp    group              cp
 weaponsmaster      20

skill              cp    skill              cp    skill              cp

Creation points: 28
Experience per level: 1000
Choice (add,drop,list,help)?
enhanced damage skill added
Choice (add,drop,list,help)?
third attack skill added
Choice (add,drop,list,help)?
trip skill added
Choice (add,drop,list,help)?
hide skill added
Choice (add,drop,list,help)?
dodge skill added
Choice (add,drop,list,help)?
Creation points: 55
Experience per level: 1750

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1451.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1452: `Dwarfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1453: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1454: `Dwarfwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 13/182 pounds.
Str: 17(17)  Int: 12(12)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 1455: `Dwarfwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1456: `Dwarfwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue whip

<<20>>
```

</details>

### Step 1457: `Dwarfwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (10 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      spear                1%
          sword                1%      whip                40%
          enhanced damage      1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1458: `Dwarfwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1459: `Dwarfwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       weaponsmaster
Creation points: 55

<<20>>
```

</details>

### Step 1460: `Dwarfwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1461: `Dwarfwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1750 experience (1750 exp to level).

<<20>>
```

</details>

### Step 1462: `Dwarfwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm              1%  spear                1%
sword                1%  whip                40%  enhanced damage      1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1463: `Dwarfwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1464: `Dwarfwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 7 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:24:02 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 7 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:24:02 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1464.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1464.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:24:02 2023⏎LF
+The system time is Tue Nov 14 22:24:02 2023
```

### Step 1465: `Dwarfwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 1466: `Dwarfwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf War] Dwarfwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1467: `Dwarfwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfwarrior                 Entrance to Mud School

<<20>>
```

</details>

### Step 1468: `Dwarfwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 1469: `Dwarfwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1469.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1470: `Dwarfwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1471: `Dwarfwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1472: `Dwarfwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1473: `Dwarfwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1474: `Dwarfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 1475: `Dwarfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver evil
```

</details>

### Step 1476: `Dwarfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver evil
```

</details>

### Step 1477: `Dwarfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1478: `Dwarfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1479: `Dwarfwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1480: `Dwarfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1481: `Dwarfwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 13/182 pounds.
Str: 17(17)  Int: 12(12)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 1482: `Dwarfwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1483: `Dwarfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1484: `Dwarfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1485: `Dwarfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1486: `Dwarfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1487: `Dwarfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1488: `Dwarfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1489: `Dwarfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1490: `Dwarfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1491: `Dwarfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1492: `Dwarfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1493: `Dwarfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1494: `Dwarfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1495: `Dwarfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1496: `Dwarfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1497: `Dwarfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1498: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 483, port 483.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1499: `Harnessimp: transfer Dwarfwarrior 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Dwarfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 1500: `Dwarfwarrior: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 1501: `Dwarfwarrior: wait_out`

Passes: stock 31 (prompt), port 31 (prompt) (ran 31).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text

The sky is getting cloudy.

<<20>>
```

</details>

### Step 1502: `Dwarfwarrior: wait_out`

Passes: stock 18 (prompt), port 18 (prompt) (ran 18).

#### Dwarfwarrior

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1503: `Dwarfwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1504: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 876, port 876.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1505: `login Dwarfwarrior`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Dwarfwarrior: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Dwarfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1505.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1506: `Dwarfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1507: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 876, port 876.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1508: `Dwarfwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 13/182 pounds.
Str: 17(17)  Int: 12(12)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 1509: `Dwarfwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1510: `Dwarfwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue whip

<<20>>
```

</details>

### Step 1511: `Dwarfwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (10 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm              1%      spear                1%
          sword                1%      whip                40%
          enhanced damage      1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1512: `Dwarfwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1513: `Dwarfwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       weaponsmaster
Creation points: 55

<<20>>
```

</details>

### Step 1514: `Dwarfwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1515: `Dwarfwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1750 experience (1750 exp to level).

<<20>>
```

</details>

### Step 1516: `Dwarfwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm              1%  spear                1%
sword                1%  whip                40%  enhanced damage      1%
scrolls              1%  staves               1%  wands                1%
recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1517: `Dwarfwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1518: `Dwarfwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:24:29 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:24:29 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1518.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1518.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:24:29 2023⏎LF
+The system time is Tue Nov 14 22:24:29 2023
```

### Step 1519: `Dwarfwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 1520: `Dwarfwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Dwarf War] Dwarfwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1521: `Dwarfwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Dwarfwarrior                 Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 1522: `Dwarfwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 1523: `Dwarfwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1523.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1524: `Dwarfwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1525: `Dwarfwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1526: `Dwarfwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1527: `Dwarfwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1528: `Dwarfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 1529: `Dwarfwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver evil
```

</details>

### Step 1530: `Dwarfwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Dwarfwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1750xp 1750tnl 0g 0silver evil
```

</details>

### Step 1531: `Dwarfwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1532: `Dwarfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1533: `Dwarfwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1534: `Dwarfwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1535: `Dwarfwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Dwarfwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: dwarf  Sex: female  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/40 items with weight 13/182 pounds.
Str: 17(17)  Int: 12(12)  Wis: 14(14)  Dex: 10(10)  Con: 15(15)
You have scored 1750 exp, and have 0 gold and 0 silver coins.
You need 1750 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are demonic.

<<20>>
```

</details>

### Step 1536: `Dwarfwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1537: `Dwarfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1538: `Dwarfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1539: `Dwarfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1540: `Dwarfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1541: `Dwarfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1542: `Dwarfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1543: `Dwarfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1544: `Dwarfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1545: `Dwarfwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1546: `Dwarfwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1547: `Dwarfwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1548: `Dwarfwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1549: `Dwarfwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1550: `Dwarfwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1551: `Dwarfwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Dwarfwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1552: `Dwarfwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Dwarfwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1553: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1167, port 1167.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1554: `Harnessimp: rngseed 1115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1115.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1555: `login Giantwarrior`

Passes: stock 26, port 26 (ran 26).

Telnet differs for Giantwarrior: stock WILL ECHO after 'Give me a password for Giantwarrior: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Giantwarrior: ', WONT ECHO after ''.

#### Giantwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Giantwarrior (Y/N)? Ok, what IS it, then? Did I get that right, Giantwarrior (Y/N)? New character.
Give me a password for Giantwarrior:
Password must be at least five characters long.
Password:
Please retype password:
Passwords don't match.
Retype password:
Please retype password:
The following races are available:
  human elf dwarf giant
What is your race (help for more information)? ROM has the following races for player characters:
  Human  the standard race
  Dwarf  good warriors and priests, cost 8 creation points
  Elf    good thieves and mages, cost 5 creation points
  Giant  huge, tough warriors, cost 6 creation points

Different races have different starting statistics, and also different
stat maximums for magic items and training.

Creation points increase the amount of experience it takes to gain a level.
For more information, see the help files for each race (i.e. 'help dwarf')
What is your race (help for more information)? Giants are the largest of the races, ranging from 9-12 feet in height.  They
are stronger than any other race, and almost as durable as the dwarves.
They aren't too bright, however, and their huge size makes them more clumsy
than the other races.  Giants make the best warriors of any race, but are
ill-suited for any other profession.

Giants resist heat and cold with nary a mark, due to their huge mass.  However,
their slow minds make them extremely vulnerable to mental attacks.  Giants,
due to their size and stamina, receive the fast healing and bash skills for
free. (Only giant warriors recive bash).
What is your race (help for more information)? That is not a valid race.
The following races are available:
  human elf dwarf giant
What is your race? (help for more information) What is your sex (M/F)? That's not a sex.
What IS your sex? Select a class [mage cleric thief warrior]: That's not a class.
What IS your class?
You may be good, neutral, or evil.
Which alignment (G/N/E)? That's not a valid alignment.
Which alignment (G/N/E)?
Do you wish to customize this character?
Customization takes time, but allows a wider range of skills and abilities.
Customize (Y/N)?
Please answer (Y/N)?

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?
That's not a valid selection. Choices are:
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Giantwarrior (Y/N)? Ok, what IS it, then? Did I get that right, Giantwarrior (Y/N)? New character.
Give me a password for Giantwarrior:
Password must be at least five characters long.
Password:
Please retype password:
Passwords don't match.
Retype password:
Please retype password:
The following races are available:
  human elf dwarf giant
What is your race (help for more information)? ROM has the following races for player characters:
  Human  the standard race
  Dwarf  good warriors and priests, cost 8 creation points
  Elf    good thieves and mages, cost 5 creation points
  Giant  huge, tough warriors, cost 6 creation points

Different races have different starting statistics, and also different
stat maximums for magic items and training.

Creation points increase the amount of experience it takes to gain a level.
For more information, see the help files for each race (i.e. 'help dwarf')
What is your race (help for more information)? Giants are the largest of the races, ranging from 9-12 feet in height.  They
are stronger than any other race, and almost as durable as the dwarves.
They aren't too bright, however, and their huge size makes them more clumsy
than the other races.  Giants make the best warriors of any race, but are
ill-suited for any other profession.

Giants resist heat and cold with nary a mark, due to their huge mass.  However,
their slow minds make them extremely vulnerable to mental attacks.  Giants,
due to their size and stamina, receive the fast healing and bash skills for
free. (Only giant warriors recive bash).
What is your race (help for more information)? That is not a valid race.
The following races are available:
  human elf dwarf giant
What is your race? (help for more information) What is your sex (M/F)? That's not a sex.
What IS your sex? Select a class [mage cleric thief warrior]: That's not a class.
What IS your class?
You may be good, neutral, or evil.
Which alignment (G/N/E)? That's not a valid alignment.
Which alignment (G/N/E)?
Do you wish to customize this character?
Customization takes time, but allows a wider range of skills and abilities.
Customize (Y/N)?
Please answer (Y/N)?

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?
That's not a valid selection. Choices are:
sword mace dagger axe staff flail whip polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1555.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1556: `Giantwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1557: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1558: `Harnessimp: snoop Giantwarrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1559: `Giantwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
% score
Giantwarrior> You are Giantwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/227 pounds.
Str: 19(19)  Int: 11(11)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 1365 exp, and have 0 gold and 0 silver coins.
You need 1365 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/227 pounds.
Str: 19(19)  Int: 11(11)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 1365 exp, and have 0 gold and 0 silver coins.
You need 1365 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1560: `Giantwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

% inventory
Giantwarrior> You are carrying:
     a map of the city of Midgaard

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1561: `Giantwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

% equipment
Giantwarrior> You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a sub issue glaive

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a sub issue glaive

<<20>>
```

</details>

### Step 1562: `Giantwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text

% skills
Giantwarrior>
Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm             40%      shield block         1%
          spear                1%      sword                1%
          whip                 1%      bash                 1%
          enhanced damage      1%      parry                1%
          rescue               1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (12 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm             40%      shield block         1%
          spear                1%      sword                1%
          whip                 1%      bash                 1%
          enhanced damage      1%      parry                1%
          rescue               1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1563: `Giantwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% spells
Giantwarrior> No spells found.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1564: `Giantwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

% groups
Giantwarrior> rom basics           warrior basics       warrior default
weaponsmaster
Creation points: 46

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       warrior default
weaponsmaster
Creation points: 46

<<20>>
```

</details>

### Step 1565: `Giantwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% affects
Giantwarrior> You are not affected by any spells.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1566: `Giantwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% worth
Giantwarrior> You have 0 gold, 0 silver, and 1365 experience (1365 exp to level).

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1365 experience (1365 exp to level).

<<20>>
```

</details>

### Step 1567: `Giantwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text

% practice
Giantwarrior> axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm             40%  shield block         1%
spear                1%  sword                1%  whip                 1%
bash                 1%  enhanced damage      1%  parry                1%
rescue               1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (9 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm             40%  shield block         1%
spear                1%  sword                1%  whip                 1%
bash                 1%  enhanced damage      1%  parry                1%
rescue               1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1568: `Giantwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% train
Giantwarrior> You can't do that here.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1569: `Giantwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
% time
Giantwarrior&gt; It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:24:49 2023⏎LF
.

&lt;&lt;20&gt;&gt;
&lt;&lt;20&gt;&gt;</pre></td><td><pre>
% time
Giantwarrior&gt; It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:24:49 2023
.

&lt;&lt;20&gt;&gt;
&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1569.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1569.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:24:49 2023⏎LF
+The system time is Tue Nov 14 22:24:49 2023
```

#### Giantwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:24:49 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:24:49 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1569.3 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1569.4 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:24:49 2023⏎LF
+The system time is Tue Nov 14 22:24:49 2023
```

### Step 1570: `Giantwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% weather
Giantwarrior> You can't see the weather indoors.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't see the weather indoors.

<<20>>
```

</details>

### Step 1571: `Giantwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

% who
Giantwarrior> [ 1  Giant War] Giantwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant War] Giantwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1572: `Giantwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

% where
Giantwarrior> Players near you:
Giantwarrior                 Entrance to Mud School

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Players near you:
Giantwarrior                 Entrance to Mud School

<<20>>
```

</details>

### Step 1573: `Giantwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

% exits
Giantwarrior> Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - A Room in Mud School
Down  - The Temple Of Mota

<<20>>
```

</details>

### Step 1574: `Giantwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
% commands
Giantwarrior&gt; cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;
&lt;&lt;20&gt;&gt;</pre></td><td><pre>
% commands
Giantwarrior&gt; cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;
&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1574.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

#### Giantwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1574.2 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1575: `Giantwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text

% help
Giantwarrior> MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1576: `Giantwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% prompt
Giantwarrior> You will no longer see prompts.


<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1577: `Giantwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% prompt
Giantwarrior> You will now see prompts.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1578: `Giantwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% prompt all
Giantwarrior> Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1579: `Giantwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

% look
Giantwarrior> Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
<<20>>
```

</details>

#### Giantwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20hp 100m 100mv>
```

</details>

### Step 1580: `Giantwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%
Giantwarrior> Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1365xp 1365tnl 0g 0silver good
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1365xp 1365tnl 0g 0silver good
```

</details>

### Step 1581: `Giantwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

% look
Giantwarrior> Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1365xp 1365tnl 0g 0silver good
<<20>>
```

</details>

#### Giantwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<20/20hp 100/100m 100/100mv 1365xp 1365tnl 0g 0silver good
```

</details>

### Step 1582: `Giantwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% prompt <<%h>>
Giantwarrior> Prompt set to <<%h>>

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1583: `Giantwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% alias
Giantwarrior> You have no aliases defined.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1584: `Giantwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% alias sc score
Giantwarrior> sc is now aliased to 'score'.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1585: `Giantwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

% alias
Giantwarrior> Your current aliases are:
    sc:  score

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1586: `Giantwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text

% score
Giantwarrior> You are Giantwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/227 pounds.
Str: 19(19)  Int: 11(11)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 1365 exp, and have 0 gold and 0 silver coins.
You need 1365 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/227 pounds.
Str: 19(19)  Int: 11(11)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 1365 exp, and have 0 gold and 0 silver coins.
You need 1365 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1587: `Giantwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% unalias sc
Giantwarrior> Alias removed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1588: `Giantwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text

% autolist
Giantwarrior>    action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1589: `Giantwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autoassist
Giantwarrior> You will now assist when needed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1590: `Giantwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autoexit
Giantwarrior> Exits will now be displayed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1591: `Giantwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autogold
Giantwarrior> Automatic gold looting set.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1592: `Giantwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autoloot
Giantwarrior> Automatic corpse looting set.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1593: `Giantwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autosac
Giantwarrior> Automatic corpse sacrificing set.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1594: `Giantwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autosplit
Giantwarrior> Automatic gold splitting set.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1595: `Giantwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text

% autolist
Giantwarrior>    action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1596: `Giantwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autoassist
Giantwarrior> Autoassist removed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1597: `Giantwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autoexit
Giantwarrior> Exits will no longer be displayed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1598: `Giantwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autogold
Giantwarrior> Autogold removed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1599: `Giantwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autoloot
Giantwarrior> Autolooting removed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1600: `Giantwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autosac
Giantwarrior> Autosacrificing removed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1601: `Giantwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% autosplit
Giantwarrior> Autosplitting removed.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1602: `Giantwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text

% autolist
Giantwarrior>    action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1603: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 488, port 488.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1604: `Harnessimp: transfer Giantwarrior 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Ok.
Giantwarrior>
Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

### Step 1605: `Giantwarrior: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
% save
Giantwarrior> Saving. Remember that ROM has automatic saving now.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 1606: `Giantwarrior: wait_out`

Passes: stock 32 (prompt), port 32 (prompt) (ran 32).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Giantwarrior>
The mayor has arrived.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
```

</details>

### Step 1607: `Giantwarrior: wait_out`

Passes: stock 16 (prompt), port 16 (prompt) (ran 16).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Giantwarrior>
The mayor leaves south.

<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text

The mayor leaves south.

<<20>>
```

</details>

### Step 1608: `Giantwarrior: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Giantwarrior>
<<20>>
<<20>>
```

</details>

#### Giantwarrior

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1609: `Giantwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

% quit
> Alas, all good things must come to an end.
Your victim has left the game.

<<20>>
```

</details>

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1610: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 873, port 873.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1611: `login Giantwarrior`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Giantwarrior: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Giantwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1611.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 1612: `Giantwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1613: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 873, port 873.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1614: `Giantwarrior: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/227 pounds.
Str: 19(19)  Int: 11(11)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 1365 exp, and have 0 gold and 0 silver coins.
You need 1365 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1615: `Giantwarrior: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 1616: `Giantwarrior: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<wielded>           a sub issue glaive

<<20>>
```

</details>

### Step 1617: `Giantwarrior: skills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (12 lines).

<details><summary>output</summary>

```text

Level  1: axe                  1%      dagger               1%
          flail                1%      mace                 1%
          polearm             40%      shield block         1%
          spear                1%      sword                1%
          whip                 1%      bash                 1%
          enhanced damage      1%      parry                1%
          rescue               1%      scrolls              1%
          staves               1%      wands                1%
          recall              50%

<<20>>
```

</details>

### Step 1618: `Giantwarrior: spells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
No spells found.

<<20>>
```

</details>

### Step 1619: `Giantwarrior: groups`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
rom basics           warrior basics       warrior default
weaponsmaster
Creation points: 46

<<20>>
```

</details>

### Step 1620: `Giantwarrior: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<20>>
```

</details>

### Step 1621: `Giantwarrior: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 0 gold, 0 silver, and 1365 experience (1365 exp to level).

<<20>>
```

</details>

### Step 1622: `Giantwarrior: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (9 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm             40%  shield block         1%
spear                1%  sword                1%  whip                 1%
bash                 1%  enhanced damage      1%  parry                1%
rescue               1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 5 practice sessions left.

<<20>>
```

</details>

### Step 1623: `Giantwarrior: train`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that here.

<<20>>
```

</details>

### Step 1624: `Giantwarrior: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023⏎LF

The system time is Tue Nov 14 22:25:17 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 8 o'clock am, Day of Thunder, 24th the Month of the Winter Wolf.
ROM started up at Tue Nov 14 22:13:20 2023

The system time is Tue Nov 14 22:25:17 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1624.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Tue Nov 14 22:13:20 2023⏎LF
+ROM started up at Tue Nov 14 22:13:20 2023
@@ hunk 1624.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Tue Nov 14 22:25:17 2023⏎LF
+The system time is Tue Nov 14 22:25:17 2023
```

### Step 1625: `Giantwarrior: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 1626: `Giantwarrior: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Giant War] Giantwarrior the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 1627: `Giantwarrior: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Giantwarrior                 Park Entrance
Harnessimp                   The Temple Of Mota

<<20>>
```

</details>

### Step 1628: `Giantwarrior: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits:
North - Promenade
East  - Park Cafe
South - Small path in the park

<<20>>
```

</details>

### Step 1629: `Giantwarrior: commands`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td><td><pre>cast        auction     buy         channels    exits       get
group       inventory   kill        look        clan        music
order       practice    rest        sit         stand       tell
unlock      wield       affects     areas       bug         changes
commands    compare     consider    count       credits     equipment
examine     help        idea        info        motd        news
read        report      rules       score       skills      socials
show        spells      story       time        typo        weather
who         whois       wizlist     worth       alias       autolist
autoassist  autoexit    autogold    autoloot    autosac     autosplit
brief       combine     compact     description delete      nofollow
noloot      nosummon    outfit      password    prompt      scroll
title       unalias     wimpy       afk         answer      deaf
emote       pmote       gossip      grats       gtell       note
pose        question    quote       quiet       reply       replay
say         unread      yell        brandish    close       drink
drop        eat         envenom     fill        give        heal
hold        list        lock        open        pick        pour
put         quaff       recite      remove      sell        take
sacrifice   value       wear        zap         backstab    bash
berserk     dirt        disarm      flee        kick        trip
enter       follow      gain        groups      hide        play
quit        recall      save        sleep       sneak       split
steal       train       visible     wake        where       authenticator
scan        term␠␠␠␠␠␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 1629.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`". @@
-steal       train       visible     wake        where␠␠␠␠␠␠␠
+steal       train       visible     wake        where       authenticator
+scan        term␠␠␠␠␠␠␠␠
```

### Step 1630: `Giantwarrior: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 1631: `Giantwarrior: prompt`

Passes: stock 2, port 2 (ran 2).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prompts.


```

</details>

### Step 1632: `Giantwarrior: prompt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prompts.

<<20>>
```

</details>

### Step 1633: `Giantwarrior: prompt all`

Passes: stock 2, port 2 (ran 2).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%hhp %mm %vmv>

<20hp 100m 100mv>
```

</details>

### Step 1634: `Giantwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Giantwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20hp 100m 100mv>
```

</details>

### Step 1635: `Giantwarrior: prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%`

Passes: stock 2, port 2 (ran 2).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %a

<20/20hp 100/100m 100/100mv 1365xp 1365tnl 0g 0silver good
```

</details>

### Step 1636: `Giantwarrior: look`

Passes: stock 2, port 2 (ran 2).

#### Giantwarrior

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<20/20hp 100/100m 100/100mv 1365xp 1365tnl 0g 0silver good
```

</details>

### Step 1637: `Giantwarrior: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 1638: `Giantwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no aliases defined.

<<20>>
```

</details>

### Step 1639: `Giantwarrior: alias sc score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
sc is now aliased to 'score'.

<<20>>
```

</details>

### Step 1640: `Giantwarrior: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (4 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    sc:  score

<<20>>
```

</details>

### Step 1641: `Giantwarrior: sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Giantwarrior the Swordpupil, level 1, 17 years old (0 hours).
Race: giant  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 4/42 items with weight 16/227 pounds.
Str: 19(19)  Int: 11(11)  Wis: 13(13)  Dex: 11(11)  Con: 14(14)
You have scored 1365 exp, and have 0 gold and 0 silver coins.
You need 1365 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are saintly.

<<20>>
```

</details>

### Step 1642: `Giantwarrior: unalias sc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alias removed.

<<20>>
```

</details>

### Step 1643: `Giantwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1644: `Giantwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 1645: `Giantwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will now be displayed.

<<20>>
```

</details>

### Step 1646: `Giantwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<20>>
```

</details>

### Step 1647: `Giantwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<20>>
```

</details>

### Step 1648: `Giantwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<20>>
```

</details>

### Step 1649: `Giantwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<20>>
```

</details>

### Step 1650: `Giantwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       ON
autogold       ON
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1651: `Giantwarrior: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autoassist removed.

<<20>>
```

</details>

### Step 1652: `Giantwarrior: autoexit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Exits will no longer be displayed.

<<20>>
```

</details>

### Step 1653: `Giantwarrior: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<20>>
```

</details>

### Step 1654: `Giantwarrior: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<20>>
```

</details>

### Step 1655: `Giantwarrior: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<20>>
```

</details>

### Step 1656: `Giantwarrior: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosplitting removed.

<<20>>
```

</details>

### Step 1657: `Giantwarrior: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Giantwarrior

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     OFF
autoexit       OFF
autogold       OFF
autoloot       OFF
autosac        OFF
autosplit      OFF
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<20>>
```

</details>

### Step 1658: `Giantwarrior: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Giantwarrior

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 1659: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1160, port 1160.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1660: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| 1.1 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | The motd's "[Hit Return to continue]" loses "[H": the port's color table reads "[H" in help text as a pyom code and sends ESC[H (cursor home, miniboa/colors.py). Help text should not go through color conversion; the help sweep (Task 12) owns it, as smoke triage assigned. Every login reads the motd. |
| 4.1 | login Harnessimp | changed |  [Hit Return to continue] |  it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the imotd at Harnessimp's login. |
| 4.2 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Harnessimp's login. |
| 8.1 | login Humage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humage's login. |
| 61.1 | login Humage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humage's login. |
| 111.1 | login Elfmage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfmage's login. |
| 164.1 | login Elfmage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfmage's login. |
| 214.1 | login Dwarfmage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfmage's login. |
| 267.1 | login Dwarfmage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfmage's login. |
| 317.1 | login Giantmage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantmage's login. |
| 370.1 | login Giantmage | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantmage's login. |
| 420.1 | login Humcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humcleric's login. |
| 473.1 | login Humcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humcleric's login. |
| 523.1 | login Elfcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfcleric's login. |
| 576.1 | login Elfcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfcleric's login. |
| 626.1 | login Dwarfcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfcleric's login. |
| 679.1 | login Dwarfcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfcleric's login. |
| 729.1 | login Giantcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantcleric's login. |
| 782.1 | login Giantcleric | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantcleric's login. |
| 832.1 | login Humthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humthief's login. |
| 885.1 | login Humthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humthief's login. |
| 935.1 | login Elfthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfthief's login. |
| 988.1 | login Elfthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfthief's login. |
| 1038.1 | login Dwarfthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfthief's login. |
| 1092.1 | login Dwarfthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfthief's login. |
| 1142.1 | login Giantthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantthief's login. |
| 1195.1 | login Giantthief | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantthief's login. |
| 1245.1 | login Humwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humwarrior's login. |
| 1298.1 | login Humwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Humwarrior's login. |
| 1348.1 | login Elfwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfwarrior's login. |
| 1401.1 | login Elfwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Elfwarrior's login. |
| 1451.1 | login Dwarfwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfwarrior's login. |
| 1505.1 | login Dwarfwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Dwarfwarrior's login. |
| 1555.1 | login Giantwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantwarrior's login. |
| 1611.1 | login Giantwarrior | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Giantwarrior's login. |

### Triage notes

- **Every unallowed hunk is Task 12's "[H" color-code bug** in the motd and imotd text (one per login).
- **Allowed (99 hunks):**
  - 66 by the "Line ends" ruling: `time` ends "ROM started up at ..." and "The system time is ..." with a bare \n in stock (act_info.c do_time, from ctime()).
  - 33 by the `commands` Allow: the port lists its kept mortal commands `authenticator`, `scan` and `term` after stock's last one (Global Constraints, port extras kept).
- **Found and fixed by this sweep (Task 11, test-first):**
  - the missing "\n\r" after a new password, a short one, a retyped one and a mismatch (comm.c 1751-1753, 1782-1784), and the echo turned off only once;
  - the class list's trailing space (comm.c 1884-1891);
  - race help: the port added a blank line before the prompt, and took any word starting "help" as help (comm.c 1810-1821);
  - the "Terminal Type" line at CON_READ_MOTD (comm.c 2062-2130);
  - the snooper of a quitting player missed "> Alas, all good things must come to an end." (close_socket's process_output(dclose, FALSE), comm.c 966-967 and 1290-1296);
  - `quit` closed the connection one pass late (comm.c 1022).
- **What matches.** All 16 race and class pairs; good, neutral and evil; both sexes; 8 with the default skills and 8 customized (list, learned, premise, info, help, a bad command, add and drop of groups and skills, an early "done", and "You must take at least 48 points"); all eight weapons (dagger, sword, staff, mace, flail, polearm, whip, axe); and the nanny's refusals of a name, a short password, a mismatch, a race, a sex, a class, an alignment, a customize answer and a weapon. Every information command matches on both servers, before and after the save, quit and new login: score, inventory, equipment, skills, spells, groups, affects, worth, practice, train, time, weather (outdoors after the login), who, where, exits, commands, help, prompt (off, on, `all`, and every bust_a_prompt code), alias, unalias, autolist and the six auto toggles.
- **No DRIFT START.** All 80 rngchecks agree.
- **No lagged step.** The wait after `save` is waited out in full: a tick's weather line can end a `wait_out` early, so the scenario sends another empty line, which joins the first on both servers (comm.c 1203-1206).
- **Telnet (a note only).** Only the port's IAC DO TTYPE and DO NAWS after the greeting differ (port extras kept: `term`).
