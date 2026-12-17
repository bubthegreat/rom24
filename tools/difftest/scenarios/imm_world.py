"""Immortal commands, part 3: the commands that make, change and remove
things, and the echoes (parity wave 4, Task 16).

Players:

- the imp (Harnessimp) and Viewer (a mortal) in mud school's entrance
  (3700);
- Lowgod, advanced to level 58 by the imp (L2, so it has every
  command here), also at 3700: the echoes and load checks against a
  lower trust;
- Nearby one room north (3757, school.are: the same area);
- Farer one room down (3001, Midgaard: another area).

The sections (act_wiz.c unless named):

- load (2431-2543): mob and obj, with and without a level, a level out
  of range, a bad vnum, bad syntax;
- clone (2312-2428): an object (a bag that holds a potion, so
  recursive_clone runs), a mob with its equipment, a player, the "both"
  form, and nothing; then at trust 55, where obj_check leaves a
  level-30 sword out of a bag's clone and refuses a level-42 scimitar
  and a level-30 mob;
- purge (2545-2621): the room, a mob, a player below the imp, a higher
  player, the imp itself;
- set (3204-3245) with each of mset (3324-3698), oset (3864-3974),
  rset (3976-4043) and sset (3248-3322): every field, its range checks,
  and the usage text; the result is shown with stat;
- string (3700-3861): every char and obj field, and the usage text;
- flag (flags.c do_flag 43-250): each field, +, -, = and a toggle, a
  flag that does not exist, and the syntax errors;
- echo (gecho), recho (the "echo" command), zecho and pecho (655-776),
  heard in the room, the area and the world, with the trust prefixes;
- dump (db.c 2790-2931: no output; s.files then compares the mem.dmp,
  mob.dmp and obj.dmp it wrote), guild (177-230: each branch, with
  `whois viewer` after each change), penalty (note.c 132-135);
- memory after the loads and after the purges (the "(in use)" count).

Each section starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 1800
IMP = "Harnessimp"
LOWGOD = "Lowgod"
VIEWER = "Viewer"
NEARBY = "Nearby"
FARER = "Farer"
MONSTER = 3702  # school.are "the monster": AB (npc, sentinel)
WIMPY = 3703  # school.are "the wimpy monster": ABH, worn helmet and cape in resets
BAG = 3032  # midgaard.are "a bag" (container)
POTION = 3041  # midgaard.are "a yellow potion of see invisible"
SCHOOL = 3700


def _section(s: Session, n: int) -> None:
    s.seed(SEED + n)


def steps(s: Session) -> None:
    """Run the commands that make, change and remove things (load, clone, purge, set) and the echoes,
    at the imp's and a lower trust."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    for who in (LOWGOD, VIEWER, NEARBY, FARER):
        s.login(who)
    s.cmd(NEARBY, "north")
    s.wait_out(NEARBY)  # act_move.c move_char: WAIT_STATE(ch, 1)
    s.cmd(FARER, "down")
    s.wait_out(FARER)
    s.cmd(IMP, "advance lowgod 58")
    s.cmd(IMP, "scroll 0")
    s.rngcheck()

    # load
    _section(s, 1)
    for line in (
        "load",
        "load bogus 3700",
        "load mob",
        "load mob abc",
        "load mob 99999",
        "load mob %d" % MONSTER,
        "load char %d" % WIMPY,
        "load obj",
        "load obj abc",
        "load obj 99999",
        "load obj %d abc" % BAG,
        "load obj %d 61" % BAG,
        "load obj %d -1" % BAG,
        "load obj %d" % BAG,
        "load obj %d 10" % POTION,
        "load obj 3010",
    ):
        s.cmd(IMP, line)
    s.cmd(LOWGOD, "load obj %d 59" % POTION)
    s.cmd(IMP, "put potion bag")
    s.cmd(IMP, "inventory")
    s.cmd(VIEWER, "look")
    s.cmd(IMP, "memory")
    s.rngcheck()

    # clone
    _section(s, 2)
    for line in (
        "clone",
        "clone obj nosuchthing",
        "clone mob nosuchone",
        "clone nosuchthing",
        "clone obj bag",
        "clone bag",
        "clone object pit",
        "clone mob viewer",
        "clone character monster",
        "load obj 3706",
        "give helmet wimpy",
        "force wimpy wear helmet",
        "clone wimpy",
        "look wimpy",
        "look 2.wimpy",
        "inventory",
        "look in bag",
        "look in 2.bag",
        "owhere potion",
        "owhere bag",
        "mwhere monster",
    ):
        s.cmd(IMP, line)
    s.cmd(VIEWER, "look")
    # obj_check (act_wiz.c 2281-2292) at trust 55 (IMMORTAL): level 20 and
    # cost 1000 at most. A new bag holds a long sword set to level 30 (it
    # fails) and a small sword (it passes), so the clone's contents
    # (recursive_clone 2294-2309) hold only the small sword. Hassan's
    # scimitar (level 42) and the acolyte (level 30) are refused outright.
    s.cmd(IMP, "load obj %d" % BAG)
    s.cmd(IMP, "load obj 3022")
    s.cmd(IMP, "load obj 3021")
    s.cmd(IMP, "set obj long level 30")
    s.cmd(IMP, "put long bag")
    s.cmd(IMP, "put small bag")
    s.cmd(IMP, "look in bag")
    s.cmd(IMP, "drop bag")
    s.cmd(IMP, "load obj 3005")
    s.cmd(IMP, "drop scimitar")
    s.cmd(IMP, "load mob 3700")
    s.cmd(IMP, "trust lowgod 55")
    s.cmd(LOWGOD, "clone obj bag")
    s.cmd(LOWGOD, "look in bag")
    s.cmd(LOWGOD, "look in 2.bag")
    s.cmd(LOWGOD, "clone obj scimitar")
    s.cmd(LOWGOD, "clone mob acolyte")
    s.cmd(LOWGOD, "clone mob wimpy")
    s.cmd(LOWGOD, "look wimpy")
    s.cmd(IMP, "trust lowgod 0")
    s.rngcheck()

    # purge
    _section(s, 3)
    s.cmd(IMP, "purge nosuchone")
    s.cmd(IMP, "purge harnessimp")
    s.cmd(IMP, "purge 2.monster")
    s.cmd(LOWGOD, "purge harnessimp")
    s.cmd(IMP, "drop all")
    s.cmd(IMP, "purge")
    s.cmd(VIEWER, "look")
    s.cmd(IMP, "purge nearby")
    s.step(2)
    s.login(NEARBY)
    s.cmd(NEARBY, "look")
    s.cmd(IMP, "memory")
    s.rngcheck()

    # set: mset
    _section(s, 4)
    s.cmd(IMP, "load mob %d" % MONSTER)
    for line in (
        "set",
        "set bogus",
        "set char",
        "set char viewer",
        "set char viewer str",
        "set char nosuchone str 18",
        "set char viewer str 2",
        "set char viewer str 30",
        "set char viewer str 17",
        "set char viewer int 30",
        "set char viewer int 16",
        "set char viewer wis 30",
        "set char viewer wis 15",
        "set char viewer dex 2",
        "set char viewer dex 16",
        "set char viewer con 30",
        "set char viewer con 17",
        "set char viewer sex 3",
        "set char viewer sex 2",
        "set char viewer class bogus",
        "set char viewer class mage",
        "set char viewer level 10",
        "set char viewer gold 123",
        "set char viewer silver 45",
        "set char viewer hp -11",
        "set char viewer hp 500",
        "set char viewer mana 30001",
        "set char viewer mana 400",
        "set char viewer move 300",
        "set char viewer practice 251",
        "set char viewer practice 12",
        "set char viewer train 51",
        "set char viewer train 7",
        "set char viewer align 1001",
        "set char viewer align -350",
        "set char viewer thirst 101",
        "set char viewer thirst 20",
        "set char viewer drunk 5",
        "set char viewer full 30",
        "set char viewer hunger -2",
        "set char viewer hunger 40",
        "set char viewer race bogus",
        "set char viewer race dragon",
        "set char viewer race elf",
        "set char viewer group 3",
        "set char viewer bogusfield 3",
        "set mob monster class mage",
        "set mob monster level 61",
        "set mob monster level 12",
        "set mob monster thirst 10",
        "set mob monster group 7",
        "set mob monster race dragon",
        "set mob monster sex 1",
        "set mob monster hp 250",
        "stat char viewer",
        "stat mob monster",
    ):
        s.cmd(IMP, line)
    s.cmd(VIEWER, "score")
    s.rngcheck()

    # set: oset, rset, sset
    _section(s, 5)
    s.cmd(IMP, "load obj %d" % BAG)
    for line in (
        "set obj",
        "set obj bag",
        "set obj nosuchthing v0 1",
        "set obj bag v0 100",
        "set obj bag value1 7",
        "set obj bag v2 3",
        "set obj bag value3 4",
        "set obj bag v4 5",
        "set obj bag extra 64",
        "set obj bag wear 16385",
        "set obj bag level 9",
        "set obj bag weight 12",
        "set obj bag cost 77",
        "set obj bag timer 30",
        "set obj bag bogusfield 1",
        "stat obj bag",
        "set room",
        "set room %d" % SCHOOL,
        "set room 99999 flags 0",
        "set room %d flags abc" % SCHOOL,
        "set room %d sector 3" % SCHOOL,
        "set room %d flags 8" % SCHOOL,
        "set room %d bogusfield 1" % SCHOOL,
        "stat room",
        "set skill",
        "set skill viewer",
        "set skill viewer dagger",
        "set skill nosuchone dagger 50",
        "set skill monster dagger 50",
        "set skill viewer nosuchskill 50",
        "set skill viewer dagger abc",
        "set skill viewer dagger 101",
        "set skill viewer dagger 75",
    ):
        s.cmd(IMP, line)
    s.cmd(VIEWER, "practice")
    s.cmd(IMP, "set spell viewer all 40")
    s.cmd(VIEWER, "skills")
    s.cmd(VIEWER, "spells")
    s.cmd(IMP, "set room %d flags 12" % SCHOOL)
    s.cmd(IMP, "set room %d sector 0" % SCHOOL)
    s.rngcheck()

    # string
    _section(s, 6)
    for line in (
        "string",
        "string char",
        "string char viewer",
        "string char viewer title",
        "string char nosuchone short A nobody",
        "string char viewer name Newname",
        "string char viewer title the Renamed",
        "string char viewer short a strung viewer",
        "string char viewer long A strung viewer stands here.",
        "string char viewer description A viewer, strung by an imp.",
        "string char viewer spec spec_fido",
        "string mob monster name monster strung",
        "string mob monster short the strung monster",
        "string mob monster long The strung monster is here.",
        "string mob monster desc A strung monster.",
        "string mob monster title the Monster",
        "string mob monster spec spec_nothing",
        "string mob monster spec spec_fido",
        "string mob monster bogusfield x",
        "string obj nosuchthing short x",
        "string obj bag name bag strung",
        "string obj bag short a strung bag",
        "string obj bag long A strung bag lies here.",
        "string obj bag ed",
        "string obj bag extended strung A strung extra description.",
        "string obj bag bogusfield x",
        "string bogus viewer name x",
        "look",
        "look strung",
        "stat mob strung",
        "stat obj strung",
    ):
        s.cmd(IMP, line)
    s.cmd(VIEWER, "who")
    s.cmd(VIEWER, "look")
    s.cmd(VIEWER, "look monster")
    s.rngcheck()

    # flag
    _section(s, 7)
    for line in (
        "flag",
        "flag mob",
        "flag mob monster",
        "flag mob monster act",
        "flag obj bag extra glow",
        "flag mob nosuchone act sentinel",
        "flag mob monster bogus sentinel",
        "flag mob monster act +aggressive",
        "flag mob monster act + aggressive",
        "flag mob monster act - aggressive",
        "peace",
        "flag mob monster act = sentinel scavenger",
        "flag mob monster act nosuchflag",
        "flag mob monster act scavenger",
        "flag mob monster aff + sanctuary",
        "flag mob monster imm + fire",
        "flag mob monster res + cold",
        "flag mob monster vuln + light",
        "flag mob monster form - edible",
        "flag mob monster parts + wings",
        "flag mob monster comm + quiet",
        "flag mob monster plr + killer",
        "flag char viewer act + sentinel",
        "flag char viewer form + edible",
        "flag char viewer parts + wings",
        "flag char viewer comm + quiet",
        "flag char viewer comm - quiet",
        "flag char viewer plr holylight",
        "flag char viewer aff + flying",
        "stat mob monster",
        "stat char viewer",
        "flag char viewer aff + invisible",
        "look",
        "holylight",
        "look",
        "flag char viewer aff - invisible",
        "flag char viewer aff - flying",
        "flag char viewer plr holylight",
        "holylight",
        "look",
        "stat char viewer",
    ):
        s.cmd(IMP, line)
    s.cmd(VIEWER, "look")
    s.rngcheck()

    # the echoes
    _section(s, 8)
    for line in (
        "echo",
        "echo A local echo.",
        "gecho",
        "gecho A global echo.",
        "zecho",
        "zecho A zone echo.",
        "pecho",
        "pecho viewer",
        "pecho nosuchone Hello.",
        "pecho viewer A personal echo.",
        "pecho lowgod A personal echo to a god.",
        "pecho monster An echo to a mob.",
    ):
        s.cmd(IMP, line)
    for line in (
        "echo A lower local echo.",
        "gecho A lower global echo.",
        "zecho A lower zone echo.",
        "pecho harnessimp A lower personal echo.",
        "pecho viewer A lower echo to a mortal.",
    ):
        s.cmd(LOWGOD, line)
    s.rngcheck()

    # dump, guild, penalty
    _section(s, 9)
    s.cmd(IMP, "dump")
    s.files("mem.dmp", "mob.dmp", "obj.dmp")
    for line in (
        "guild",
        "guild viewer",
        "guild nosuchone rom",
        "guild viewer bogusclan",
        "whois viewer",
        "guild viewer loner",
        "whois viewer",
        "guild viewer none",
        "whois viewer",
        "guild monster loner",
        "guild viewer loner",
        "guild viewer n",
        "whois viewer",
    ):
        s.cmd(IMP, line)
    s.cmd(VIEWER, "who")
    s.cmd(IMP, "penalty")
    s.cmd(IMP, "penalty list")
    s.cmd(LOWGOD, "penalty list")
    s.rngcheck()
