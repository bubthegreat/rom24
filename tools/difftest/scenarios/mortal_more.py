"""The mortal commands no sweep typed before (parity wave 5, Task 12).

tests/tools/test_sweep_command_audit.py reads stock interp.c's cmd_table
and every scenario's step lines, and fails while a cmd_table entry below
LEVEL_IMMORTAL is never typed. Before this sweep it listed 27 entries:
`hit`, `areas`, `bug`, `compare`, `consider`, `count`, `info`, `read`,
`socials`, `show`, `typo`, `alia`, `brief`, `combine`, `compact`, `delet`,
`noloot`, `nosummon`, `outfit`, `heal`, `bs`, `murde`, `murder`, `gain`,
`go`, `qui` and `rent`. This sweep types each of them, and `'` too (the
communication sweep already typed it).

Players: the imp (Harnessimp); Pilgrim, a thief who takes the default
skills (40 creation points); Rival, a cleric who customizes (47 points:
weaponsmaster, transportation and healing) and is raised to level 30;
Quester, a warrior who stays at level 1 until the consider section. They
work in Limbo (limbo.are 2: no mob lives in its area, so a loaded mob
stays).

Mobs (stock areas): midgaard.are 3065 "the beggar" (no spec_fun; an NPC
has COMM_NOSHOUT, db.c create_mobile 1562, so its yell is "You can't
yell." to itself), 3012 "the healer" (ACT_IS_HEALER, spec_cast_adept)
and newthalos.are 9500 "the guildmaster" (ACT_GAIN, ACT_TRAIN,
ACT_PRACTICE). The healer and the guildmaster are ACT_NOPURGE, so the
imp purges each by name.

Sections (each starts with its own seed and ends with an rngcheck):

- outfit (act_wiz.c do_outfit 232-292): Pilgrim at level 1 takes off and
  drops the school gear (it melts), so nothing is worn, and outfits;
  again, with everything worn; with sword at 100% and no weapon (the
  weapon_table loop picks the best-learned weapon: a sword, not the
  thief's dagger); with a two-handed weapon wielded (the imp sets a
  small sword's v4 to WEAPON_TWO_HANDS), so no shield is added; with
  nothing wielded again (a sword and a shield); and at level 6 ("Find it
  yourself!");
- murder (fight.c do_murde 2654-2658, do_murder 2662-2720): `murder` at
  level 1 (the entry is level 5, so interpret finds no command: "Huh?"),
  the `murde` guard, no argument, not here, oneself, the beggar, while
  fighting ("You do the best you can!"), kill stealing, an unclanned
  player (is_safe) and a clanned one (the victim yells, check_killer
  makes Pilgrim a KILLER, and the imp pardons him);
- consider (act_info.c do_consider 2321-2357, fight.c is_safe 990-1093):
  no argument, not here, oneself, the beggar at each side of each level
  gap the function tests (-10 and -9, -5 and -4, -2 and -1, 1 and 2, 4
  and 5, 9 and 10), a trainer (is_safe: "I don't think Mota would
  approve."), and players: an unclanned one considering, a clanned one
  at an unclanned one, two clanned ones (2 and -2 levels apart), and a
  level gap over 8;
- gain (skills.c do_gain 44-247): away from a trainer; then at one: no
  argument (the trainer says "Pardon me?"), `list` (a thief's and a
  cleric's), `convert` with too few and enough practices, `points` with
  too few trains, with 40 points (Pilgrim) and with 47 (Rival); a group
  known, beyond the class, with too few trains, and gained; a skill that
  is a spell, known, beyond the class, with too few trains, and gained;
  group 0 ("rom basics" is never gained: gn > 0) and an unknown word;
- combine and compact (act_info.c do_combine 901-913, do_compact
  834-846): three breads carried and two on the floor; combine is on for
  a new character (save.c load_char_obj 557), so `combine` turns it off
  and on again, with `inventory` and `look`; compact on drops the blank
  line before the prompt, then off;
- nosummon and noloot (act_info.c do_nosummon 950-975, do_noloot
  915-929; magic.c spell_summon 4314-4347; act_obj.c can_loot 58-87 and
  get_obj 117-121; fight.c make_corpse 1453 clears PLR_CANLOOT): a new
  character starts immune to summon (save.c load_char_obj 556), so
  Pilgrim's first `nosummon` clears it and Rival's summon lands; his
  second sets it and the summon fails. Pilgrim sets noloot and the imp
  slays him: Rival's loot is refused, since make_corpse cleared the bit;
  Pilgrim sets it again and Rival takes the bread; Pilgrim clears it and
  Rival is refused (the container: "You can't do that."; the corpse
  itself: "Corpse looting is not permitted."); the owner takes the rest;
- the guards and the punctuation (act_comm.c do_rent 1379, do_delet 45;
  alias.c do_alia 98; act_comm.c do_say 746): `rent`, `alia`, `delet`;
  `qui`, which interpret runs as `quiet` (interp.c 421-428: "quiet" comes
  before "qui" in cmd_table), so do_qui's own text cannot be reached;
  `go`, which runs `gossip` for a mortal the same way; `'` as say, with
  and without text;
- backstab as `bs` (fight.c do_backstab 2727-2800): no argument,
  oneself, a hurt victim, the backstab itself at 100%, and while
  fighting;
- hit (fight.c do_kill 2588-2652): no argument, oneself ("You hit
  yourself.  Ouch!") and the beggar;
- the information commands: `areas` (db.c do_areas 2725-2754, with and
  without an argument), `socials` (act_info.c 586-604), `show` and
  `brief` (act_info.c 820-860) with `score` and `look`, `info` (skills.c
  do_groups 835-900: known, all, one group, none), `read` (act_info.c
  do_read 1242-1245: do_look), `compare` (act_info.c 2149-2256: no
  argument, not carried, nothing comparable worn, weapons better, worse
  and the same object, other types, food, and armor the same and
  better);
- heal (healer.c do_heal 41-190): away from a healer, the list, an
  unknown word, too little gold, cure light, mana and refresh;
- count (act_info.c do_count 2082-2102): the most so far today, a
  wizinvis imp not counted, and after Quester quits;
- bug and typo (act_comm.c do_bug 1365-1370, do_typo 1372-1377; db.c
  append_file 3257-3279): the reply, with and without text (no text
  writes no line), from two rooms, and from an NPC (the imp switched
  into the beggar: append_file writes nothing for an NPC, db.c
  3261-3262). The switched imp also takes the NPC branches of
  `nosummon` (IMM_SUMMON on and off, seen in `stat mob`), `noloot`,
  `gain` and `info` (each returns at once) and `outfit` ("Find it
  yourself!"). Stock writes bugs.txt and typos.txt
  (merc.h 2050-2051) and the port bug.txt and typo.txt (wave-5 ruling
  "bug and typo file names stay"): `s.files` compares the contents
  across the two names, each read from its own server's working
  directory (the harness's temp workdirs, never the repo's own files).

Every command that sets a wait state (murder, kill, backstab, cast,
heal) is waited out before that player's next command (Global
Constraints, "Sweep scenarios wait out lag"). A fight is stopped with the
imp's `peace` first, so the wait_out step holds no fight round.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Answers, Session

IMP = "Harnessimp"
PILGRIM = "Pilgrim"
RIVAL = "Rival"
QUESTER = "Quester"
PLAYERS = (PILGRIM, RIVAL, QUESTER)
SEED = 312000

ARENA = 2  # limbo.are "Limbo"
VOID = 1  # limbo.are "The Void": Pilgrim waits here to be summoned
BEGGAR = 3065  # midgaard.are "the beggar": no spec_fun
HEALER = 3012  # midgaard.are "the healer": ACT_IS_HEALER
TRAINER = 9500  # newthalos.are "the guildmaster": ACT_GAIN
BREAD = 3011  # midgaard.are "a bread"
SMALL_SWORD = 3021  # midgaard.are "a small sword"
LONG_SWORD = 3022  # midgaard.are "a long sword"
CAP = 3061  # midgaard.are "a leather cap": armor, head
MOB_HP = 30000
WEAPON_TWO_HANDS = 32  # merc.h (F)

PILGRIM_ANSWERS: Answers = {r"Select a class": "thief", r"Your choice\?": "dagger"}
RIVAL_ANSWERS: Answers = {
    r"Select a class": "cleric",
    r"Customize \(Y/N\)\?": "y",
    r"Choice \(add,drop,list,help\)\?": ["add weaponsmaster", "add transportation", "add healing", "done"],
    r"Your choice\?": "mace",
}

# do_consider's level gaps (act_info.c 2348-2354), each from both sides.
CONSIDER_GAPS = (-10, -9, -5, -4, -2, -1, 1, 2, 4, 5, 9, 10)
PILGRIM_LEVEL = 20


def section(s: Session, n: int) -> None:
    """Each section starts with its own seed; the one before ends with an
    rngcheck."""
    s.seed(SEED + n)


def beggar(s: Session, level: int) -> None:
    """Load the beggar at a level with the hit points the sweep needs, and heal it."""
    s.cmd(IMP, "load mob %d" % BEGGAR)
    s.cmd(IMP, "set char beggar hp %d" % MOB_HP)
    s.cmd(IMP, "set char beggar level %d" % level)
    s.cmd(IMP, "restore beggar")


def fight_over(s: Session, who: str) -> None:
    """The imp ends the fight; then ``who``'s lag is waited out."""
    s.cmd(IMP, "peace")
    s.wait_out(who)


def section_outfit(s: Session) -> None:
    """outfit: remove and drop the gear, then outfit again."""
    section(s, 1)
    s.cmd(PILGRIM, "equipment")
    for item in ("banner", "vest", "dagger", "shield"):
        s.cmd(PILGRIM, "remove %s" % item)
    s.cmd(PILGRIM, "drop all")
    s.cmd(IMP, "purge")
    s.cmd(PILGRIM, "equipment")
    s.cmd(PILGRIM, "outfit")
    s.cmd(PILGRIM, "equipment")
    s.cmd(PILGRIM, "outfit")
    s.cmd(PILGRIM, "inventory")
    # The weapon loop (act_wiz.c 256-266) picks the best-learned weapon.
    s.cmd(PILGRIM, "remove dagger")
    s.cmd(PILGRIM, "drop dagger")
    s.cmd(IMP, "purge")
    s.cmd(IMP, "set skill %s sword 100" % PILGRIM)
    s.cmd(PILGRIM, "outfit")
    s.cmd(PILGRIM, "equipment")
    # A two-handed weapon: no shield (act_wiz.c 280-289). The imp makes a
    # small sword two-handed (v4 WEAPON_TWO_HANDS, merc.h (F)).
    for item in ("sword", "shield"):
        s.cmd(PILGRIM, "remove %s" % item)
        s.cmd(PILGRIM, "drop %s" % item)
    s.cmd(IMP, "purge")
    s.cmd(IMP, "load obj %d" % SMALL_SWORD)
    s.cmd(IMP, "set obj small v4 %d" % WEAPON_TWO_HANDS)
    s.cmd(IMP, "give small %s" % PILGRIM)
    s.cmd(PILGRIM, "wield small")
    s.cmd(PILGRIM, "outfit")
    s.cmd(PILGRIM, "equipment")
    s.cmd(PILGRIM, "remove small")
    s.cmd(PILGRIM, "drop small")
    s.cmd(IMP, "purge")
    s.cmd(PILGRIM, "outfit")
    s.cmd(PILGRIM, "equipment")
    s.cmd(IMP, "advance %s 6" % PILGRIM)
    s.cmd(PILGRIM, "outfit")
    s.cmd(IMP, "stat char %s" % PILGRIM)
    s.rngcheck()


def section_murder(s: Session) -> None:
    """murder: refused below level 5, then the forms and refusals at level 5 and over."""
    section(s, 2)
    beggar(s, 5)
    # murder is a level-5 entry: at level 1 interpret finds no command.
    s.cmd(QUESTER, "murder beggar")
    s.cmd(IMP, "advance %s %d" % (PILGRIM, PILGRIM_LEVEL))
    s.cmd(IMP, "restore %s" % PILGRIM)
    s.cmd(PILGRIM, "murde beggar")
    s.cmd(PILGRIM, "murder")
    s.cmd(PILGRIM, "murder nobody")
    s.cmd(PILGRIM, "murder pilgrim")
    s.cmd(PILGRIM, "murder beggar")
    fight_over(s, PILGRIM)
    s.rngcheck()
    # Fighting (the beggar starts it, so Pilgrim has no lag of his own).
    s.cmd(IMP, "force beggar kill %s" % PILGRIM)
    s.cmd(PILGRIM, "murder beggar")
    s.cmd(IMP, "peace")
    # Kill stealing: the beggar fights Rival.
    s.cmd(IMP, "force beggar kill %s" % RIVAL)
    s.cmd(PILGRIM, "murder beggar")
    s.cmd(IMP, "peace")
    s.rngcheck()
    # Players: Pilgrim unclanned, then both clanned.
    s.cmd(PILGRIM, "murder %s" % RIVAL)
    for who in (PILGRIM, RIVAL):
        s.cmd(IMP, "guild %s rom" % who)
    s.cmd(PILGRIM, "murder %s" % RIVAL)
    fight_over(s, PILGRIM)
    s.cmd(IMP, "stat char %s" % PILGRIM)
    s.cmd(IMP, "pardon %s killer" % PILGRIM)
    for who in (PILGRIM, RIVAL):
        s.cmd(IMP, "restore %s" % who)
    s.cmd(IMP, "purge")
    s.rngcheck()


def section_consider(s: Session) -> None:
    """consider: the refusals, then the beggar at each level gap from the player."""
    section(s, 3)
    beggar(s, PILGRIM_LEVEL)
    s.cmd(PILGRIM, "consider")
    s.cmd(PILGRIM, "consider nobody")
    s.cmd(PILGRIM, "consider self")
    for gap in CONSIDER_GAPS:
        s.cmd(IMP, "set char beggar level %d" % (PILGRIM_LEVEL + gap))
        s.cmd(PILGRIM, "consider beggar")
    s.cmd(IMP, "load mob %d" % TRAINER)
    s.cmd(PILGRIM, "consider guildmaster")
    s.cmd(IMP, "purge guildmaster")  # ACT_NOPURGE: only a purge by name removes it
    s.cmd(IMP, "purge")
    # Players (fight.c is_safe 1063-1088).
    s.cmd(IMP, "advance %s 22" % QUESTER)
    s.cmd(QUESTER, "consider %s" % PILGRIM)  # Quester is in no clan
    s.cmd(PILGRIM, "consider %s" % QUESTER)  # Quester is in no clan
    s.cmd(IMP, "guild %s rom" % QUESTER)
    s.cmd(PILGRIM, "consider %s" % QUESTER)  # 22 - 20: "Do you feel lucky, punk?"
    s.cmd(PILGRIM, "consider %s" % RIVAL)  # Rival is level 30
    s.cmd(RIVAL, "consider %s" % PILGRIM)  # 30 > 20 + 8: "Pick on someone your own size."
    s.cmd(QUESTER, "consider %s" % PILGRIM)  # 20 - 22
    s.cmd(IMP, "guild %s none" % QUESTER)
    s.rngcheck()


def section_gain(s: Session) -> None:
    """gain: the list, with and without a trainer, convert, and the refusals."""
    section(s, 4)
    s.cmd(PILGRIM, "gain list")
    s.cmd(IMP, "load mob %d" % TRAINER)
    s.cmd(PILGRIM, "gain")
    s.cmd(PILGRIM, "gain list")
    s.cmd(RIVAL, "gain list")
    s.cmd(IMP, "set char %s practice 5" % PILGRIM)
    s.cmd(PILGRIM, "gain convert")
    s.cmd(IMP, "set char %s practice 25" % PILGRIM)
    s.cmd(PILGRIM, "gain convert")
    s.cmd(IMP, "set char %s train 1" % PILGRIM)
    s.cmd(PILGRIM, "gain points")
    s.cmd(IMP, "set char %s train 2" % PILGRIM)
    s.cmd(PILGRIM, "gain points")  # 40 points: "There would be no point in that."
    s.cmd(IMP, "set char %s train 3" % RIVAL)
    s.cmd(RIVAL, "gain points")  # 47 points
    s.cmd(IMP, "stat char %s" % RIVAL)
    # Groups (thief ratings, const.c group_table).
    s.cmd(PILGRIM, "gain thief default")
    s.cmd(PILGRIM, "gain enchantment")
    s.cmd(PILGRIM, "gain weather")  # rating 8, train 2
    # Skills.
    s.cmd(PILGRIM, "gain fireball")
    s.cmd(PILGRIM, "gain backstab")
    s.cmd(PILGRIM, "gain bash")
    s.cmd(PILGRIM, "gain lore")  # rating 4, train 2
    s.cmd(IMP, "set char %s train 20" % PILGRIM)
    s.cmd(PILGRIM, "gain weather")
    s.cmd(PILGRIM, "gain lore")
    s.cmd(PILGRIM, "gain rom basics")
    s.cmd(PILGRIM, "gain frobnicate")
    s.cmd(PILGRIM, "gain list")
    s.cmd(IMP, "stat char %s" % PILGRIM)
    s.cmd(IMP, "purge guildmaster")
    s.rngcheck()


def section_combine(s: Session) -> None:
    """combine: the inventory and look with five breads, before and after."""
    section(s, 5)
    for _ in range(5):
        s.cmd(IMP, "load obj %d" % BREAD)
    s.cmd(IMP, "drop bread")
    s.cmd(IMP, "drop bread")
    for _ in range(3):
        s.cmd(IMP, "give bread %s" % PILGRIM)
    for line in ("inventory", "look", "combine", "inventory", "look", "combine", "inventory"):
        s.cmd(PILGRIM, line)
    for line in ("compact", "inventory", "look", "compact", "look"):
        s.cmd(PILGRIM, line)
    s.cmd(PILGRIM, "drop all.bread")
    s.cmd(IMP, "purge")
    s.rngcheck()


def section_summon_loot(s: Session) -> None:
    """nosummon with a summon cast on the player, then a corpse with noloot set and cleared."""
    section(s, 6)
    s.cmd(IMP, "guild %s none" % PILGRIM)
    s.cmd(IMP, "set skill %s summon 100" % RIVAL)
    s.cmd(IMP, "transfer %s %d" % (PILGRIM, VOID))
    s.cmd(PILGRIM, "nosummon")
    s.cmd(RIVAL, "cast summon %s" % PILGRIM)
    s.wait_out(RIVAL)
    s.cmd(PILGRIM, "nosummon")
    s.cmd(RIVAL, "cast summon %s" % PILGRIM)
    s.wait_out(RIVAL)
    s.rngcheck()
    # The corpse. A new character starts with PLR_NOSUMMON (save.c
    # load_char_obj 556), so the first nosummon above cleared it.
    s.cmd(IMP, "load obj %d" % BREAD)
    s.cmd(IMP, "give bread %s" % PILGRIM)
    s.cmd(PILGRIM, "noloot")
    s.cmd(IMP, "slay %s" % PILGRIM)
    s.cmd(RIVAL, "look in corpse")
    s.cmd(RIVAL, "get all corpse")  # make_corpse cleared PLR_CANLOOT
    s.cmd(PILGRIM, "noloot")
    s.cmd(RIVAL, "get bread corpse")
    s.cmd(PILGRIM, "noloot")
    s.cmd(RIVAL, "get all corpse")
    s.cmd(RIVAL, "get corpse")  # get_obj's own can_loot (act_obj.c 117-121)
    s.rngcheck()
    s.cmd(IMP, "transfer %s" % PILGRIM)
    s.cmd(PILGRIM, "stand")
    s.cmd(PILGRIM, "get all corpse")  # the owner may always loot
    s.cmd(PILGRIM, "wear all")
    s.cmd(PILGRIM, "equipment")
    s.cmd(RIVAL, "drop bread")
    s.cmd(IMP, "purge")
    for who in (PILGRIM, RIVAL):
        s.cmd(IMP, "restore %s" % who)
    s.cmd(IMP, "guild %s rom" % PILGRIM)
    s.cmd(IMP, "stat char %s" % PILGRIM)
    s.rngcheck()


def section_guards(s: Session) -> None:
    """Short and odd forms of commands in Limbo: rent, alia, alias, delet, qui, go north and a bare '."""
    section(s, 7)
    for line in ("rent", "alia", "alia lk look", "alias", "delet", "qui", "qui", "go north", "'Hello from Limbo.", "'"):
        s.cmd(PILGRIM, line)
    s.rngcheck()


def section_backstab_hit(s: Session) -> None:
    """backstab on the beggar: the refusals, a hurt target and a hit."""
    section(s, 8)
    beggar(s, 5)
    s.cmd(IMP, "set skill %s backstab 100" % PILGRIM)
    s.cmd(PILGRIM, "bs")
    s.cmd(PILGRIM, "bs pilgrim")
    # Hurt: hit 30 of 30000 (fight.c do_backstab 2768-2773).
    s.cmd(IMP, "set char beggar hp 30")
    s.cmd(IMP, "restore beggar")
    s.cmd(IMP, "set char beggar hp %d" % MOB_HP)
    s.cmd(PILGRIM, "bs beggar")
    s.cmd(IMP, "restore beggar")
    s.cmd(PILGRIM, "bs beggar")
    fight_over(s, PILGRIM)
    s.rngcheck()
    # Fighting: "You're facing the wrong end." (2742-2746)
    s.cmd(IMP, "force beggar kill %s" % PILGRIM)
    s.cmd(PILGRIM, "bs beggar")
    s.cmd(IMP, "peace")
    s.rngcheck()
    s.cmd(PILGRIM, "hit")
    s.cmd(PILGRIM, "hit pilgrim")
    fight_over(s, PILGRIM)
    s.cmd(PILGRIM, "hit beggar")
    fight_over(s, PILGRIM)
    s.cmd(IMP, "restore %s" % PILGRIM)
    s.cmd(IMP, "purge")
    s.rngcheck()


def section_information(s: Session) -> None:
    """areas, socials, show, brief, info, read and compare, with a cap, swords and bread given to the player."""
    section(s, 9)
    for line in ("areas", "areas all", "socials", "show", "score", "show", "brief", "look", "brief", "look"):
        s.cmd(PILGRIM, line)
    for line in ("info", "info all", "info weather", "info frobnicate"):
        s.cmd(PILGRIM, line)
    # read is do_look (act_info.c do_read 1242-1245).
    for vnum in (CAP, SMALL_SWORD, LONG_SWORD, BREAD, BREAD):
        s.cmd(IMP, "load obj %d" % vnum)
    for item in ("cap", "small", "long", "bread", "bread"):
        s.cmd(IMP, "give %s %s" % (item, PILGRIM))
    for line in ("read", "read cap", "read frobnicate"):
        s.cmd(PILGRIM, line)
    for line in (
        "compare",
        "compare frobnicate",
        "compare cap frobnicate",
        "compare cap",
        "compare long",
        "compare small",
        "compare long small",
        "compare small long",
        "compare small small",
        "compare cap long",
        "compare cap vest",  # a worn object is not carried (get_obj_carry)
        "compare bread 2.bread",
    ):
        s.cmd(PILGRIM, line)
    # Armor (act_info.c 2214-2217): a second cap against the worn one, the
    # same, then one the imp made better (v0).
    s.cmd(PILGRIM, "wear cap")
    s.cmd(IMP, "load obj %d" % CAP)
    s.cmd(IMP, "give cap %s" % PILGRIM)
    s.cmd(PILGRIM, "compare cap")
    s.cmd(PILGRIM, "drop cap")
    s.cmd(IMP, "purge")
    s.cmd(IMP, "load obj %d" % CAP)
    s.cmd(IMP, "set obj cap v0 10")
    s.cmd(IMP, "give cap %s" % PILGRIM)
    s.cmd(PILGRIM, "compare cap")
    s.cmd(PILGRIM, "remove cap")
    s.cmd(PILGRIM, "drop all.cap")
    s.cmd(PILGRIM, "drop all.bread")
    s.cmd(PILGRIM, "drop long")
    s.cmd(PILGRIM, "drop small")
    s.cmd(IMP, "purge")
    s.rngcheck()


def section_heal(s: Session) -> None:
    """heal at a healer: with no healer, no money, a bad word, then the paid light, mana and refresh."""
    section(s, 10)
    s.cmd(PILGRIM, "heal")
    s.cmd(IMP, "load mob %d" % HEALER)
    s.cmd(IMP, "set char %s gold 0" % PILGRIM)
    s.cmd(IMP, "set char %s silver 0" % PILGRIM)
    s.cmd(IMP, "set char %s hp 1000" % PILGRIM)
    s.cmd(PILGRIM, "heal")
    s.cmd(PILGRIM, "heal frobnicate")
    s.cmd(PILGRIM, "heal light")
    s.cmd(IMP, "set char %s gold 200" % PILGRIM)
    for line in ("heal light", "heal mana", "heal refresh"):
        s.cmd(PILGRIM, line)
        s.wait_out(PILGRIM)
    s.cmd(IMP, "purge healer")  # ACT_NOPURGE
    s.cmd(IMP, "stat char %s" % PILGRIM)
    s.rngcheck()


def section_count(s: Session) -> None:
    """count: how many players it shows, with an imp hidden by wizinvis and a player who quits."""
    section(s, 11)
    s.cmd(PILGRIM, "count")
    s.cmd(IMP, "wizinvis")
    s.cmd(PILGRIM, "count")
    s.cmd(IMP, "wizinvis")
    s.cmd(QUESTER, "quit")
    s.cmd(PILGRIM, "count")
    s.rngcheck()


def section_bug_typo(s: Session) -> None:
    """bug and typo: with and without text, from two players in different rooms."""
    section(s, 12)
    s.cmd(PILGRIM, "bug The beggar in Limbo never begs.")
    s.cmd(PILGRIM, "typo Teh beggar.")
    s.cmd(PILGRIM, "bug")
    s.cmd(PILGRIM, "typo")
    s.cmd(IMP, "transfer %s %d" % (RIVAL, VOID))
    s.cmd(RIVAL, "bug A second line, from The Void.")
    s.cmd(RIVAL, "typo A second typo.")
    # An NPC (the imp switched into the beggar): append_file writes
    # nothing for an NPC (db.c 3261-3262), and the other commands take
    # their NPC branches.
    beggar(s, 5)
    s.cmd(IMP, "switch beggar")
    s.cmd(IMP, "nosummon")  # act_info.c 952-962: IMM_SUMMON
    s.cmd(IMP, "return")
    s.cmd(IMP, "stat mob beggar")
    s.cmd(IMP, "switch beggar")
    for line in (
        "nosummon",
        "noloot",
        "gain list",
        "outfit",
        "info",
        "bug A bug from a mob.",
        "typo A typo from a mob.",
    ):
        s.cmd(IMP, line)
    s.cmd(IMP, "return")
    s.cmd(IMP, "stat mob beggar")
    s.cmd(IMP, "purge")
    s.files(("bugs.txt", "bug.txt"), ("typos.txt", "typo.txt"))
    s.rngcheck()


def steps(s: Session) -> None:
    """Make the imp and four players, then run each of the mortal sections."""
    s.make_imp(IMP)
    s.login(PILGRIM, answers=PILGRIM_ANSWERS)
    s.login(RIVAL, answers=RIVAL_ANSWERS)
    s.login(QUESTER)
    s.seed(SEED)
    s.cmd(IMP, "scroll 0")
    s.cmd(IMP, "goto %d" % ARENA)
    for who in PLAYERS:
        s.cmd(who, "scroll 0")
        s.cmd(IMP, "transfer %s" % who)
    s.cmd(IMP, "advance %s 30" % RIVAL)
    s.cmd(IMP, "restore room")
    s.rngcheck()
    section_outfit(s)
    section_murder(s)
    section_consider(s)
    section_gain(s)
    section_combine(s)
    section_summon_loot(s)
    section_guards(s)
    section_backstab_hit(s)
    section_information(s)
    section_heal(s)
    section_count(s)
    section_bug_typo(s)
