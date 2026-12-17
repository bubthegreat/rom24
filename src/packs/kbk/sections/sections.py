"""What KBK keeps on a thing that stock does not (KBK merc.h *_index_data,
char_data, pc_data, affect_data). Each field has KBK's default.

Every character has KBK's char_data (``Char``): a player in its ``Player``
section, a mob in its ``Mob`` one. Read them with
``api.pack_module("kbk/lib/state.py").char(ch)``.

Left out, as only C plumbing: the list links (next, next_in_room), the
buffers (buffer, the text editor's entering_text,
entered_text and end_fun), extracted and valid (the engine's), status
(set nowhere), progtypes (the engine's progs), pc_data security and helpid
(OLC: the engine has none), save_timer (the engine saves its own way) and
confirm_delete. Left for the port that uses it: pc_data old (a shapeshifted
one's true form) and affect_data end_fun (a function). char_data ghost is
KBK's ghost timer; this pack's ghosts are its own (Player.ghost).
"""

from __future__ import annotations

from pydantic import AliasChoices, Field

from rom24 import api


def _also(name: str, other: str) -> AliasChoices:
    """The field reads ``other`` too: the area converter's name for it."""
    return AliasChoices(name, other)


class Char(api.Section):
    """KBK merc.h struct char_data, what stock's lacks. The names are KBK's,
    in Python's style (numAttacks: num_attacks). A character is kept by its
    instance id (0: none), a room by its vnum."""

    unholy_name: str = ""
    last_fought: int = 0
    last_fight_time: int = 0
    last_fight_name: str = ""
    dream: int = 0
    defending: int = 0
    hunting: int = 0
    alarm: int = 0
    temple: int = 3054  # TEMPLE_MIDGAARD
    cabal: str = ""  # cabal_table's name, lowercase
    drain_level: int = 0  # levels drained: counted in blows and damage
    noregen_dam: int = 0  # damage of fire and acid that does not heal by regeneration
    # The live value, with what affects add, and the player's own (base_*).
    num_attacks: int = Field(0, validation_alias=_also("num_attacks", "attacks"))  # AMOD
    base_num_attacks: int = 0
    enhanced_dam_mod: float = Field(100.0, validation_alias=_also("enhanced_dam_mod", "enhanced_percent"))  # ENHA
    base_enhanced_dam_mod: float = 100.0
    regen_rate: int = Field(0, validation_alias=_also("regen_rate", "regen"))  # REGEN
    base_regen: int = 0
    dam_mod: int = Field(100, validation_alias=_also("dam_mod", "damage_percent"))  # DMOD: % of damage taken
    base_dam_mod: int = 100
    quest_credits: int = 0
    gold_bank: int = 0
    exp_total: int = 0
    specs: list[str] = []  # WSPEC: extended_flags
    mprog_delay: int = 0
    pause: int = 0  # rounds since a blow: the adrenaline that keeps one from quitting
    hometown: int = 1  # hometown_table: 1 Midgaard, 2 New Thalos, 3 Arkham, 4 Naiadia, 5 Asgard; asked at creation (hooks/creation.py), changed by `hometown`
    eavesdrop: int = 0
    cloaked: int = 0
    set_items_worn: list[int] = [0] * 6  # MAX_SET_TYPES
    owner: int = 0  # the id of the one who sent this mob (a sequestered demon's caster)
    # Read from the files of before, never written: one's own name is the
    # engine's now (Living.true_name), and the second weapon is worn at the
    # pack's place "dual_wield" (a file of before keeps it carried).
    original_name: str = Field("", exclude=True)
    dual_wield: int = Field(0, exclude=True)


@api.section("area", "kbk")
class Area(api.Section):
    """KBK's data on an area: who built it, its security level and whether it counts for exploration."""

    builders: str = ""
    security: int = 9
    explore: bool = False  # it counts for exploration


@api.section("room", "kbk")
class Room(api.Section):
    """KBK's data on a room: the cabal that holds it and its progs."""

    cabal: str = ""
    progs: dict[str, str] = {}  # a trigger to the name of KBK's function


@api.section("mob", "kbk")
class Mob(Char):
    """A mob's char_data (Char): its index's, then its own."""

    ghosts: bool = False  # in its last fight only ghosts were its foes
    progs: dict[str, str] = {}


@api.section("object", "kbk")
class Object(api.Section):
    """KBK's data on an object: its extra item type, who may use it, its limit, progs and the marks of a corpse or a ghostly thing."""

    item_type: str = ""  # KBK's, where the engine has none: "skeleton", "instrument"
    restrict: list[str] = []  # who may use it: restrict_flags
    limit: int = 0  # how many may be in the game; 0: any number
    cabal: int = 0
    # Read from the files of before, never written: KBK's own locations
    # (APPLY_REGENERATION and up) are among the object's affects now.
    affects: list[list[int]] = Field([], exclude=True)
    progs: dict[str, str] = {}
    ghostly: bool = False  # only a ghost can have it, and it counts toward no limit
    held: bool = False  # a living player has had it, so a ghost leaves it alone
    owner_class: str = ""  # a corpse: the class of the one who died (fight.c 3757)
    no_phylactery: bool = False  # a corpse: the ritual of abominations was done on it
    corpse_of: str = "none"  # a corpse: the name of whom it was (fight.c 3675, 3733); disguise takes it


@api.section("player", "kbk")
class Player(Char):
    """A player's char_data (Char), and KBK merc.h struct pc_data, what
    stock's lacks."""

    newbie: bool = True  # KBK sets it when a character is made (comm.c 2541); `newbie off` and extra.c 350 clear it
    extitle: str = ""
    imm_death: str = ""
    smite: str = ""
    death_timer: int = 0
    death_status: int = 0
    ghost_timer: int = 0  # KBK char_data ghost: ticks left as a short ghost after a death (lib/sys_fight.py)
    ethos: int = 0  # 1000 lawful, 0 neutral, -1000 chaotic
    oalign: int = 0
    oethos: int = 0
    sp: int = 0
    special: int = 0
    quest: int = 0
    induct: int = 0
    empire: int = 0
    lich: int = 0
    killed: list[int] = [0, 0]  # PK_KILLED, MOB_KILLED
    kills: list[int] = [0, 0, 0, 0]  # PK_KILLS, PK_GOOD, PK_NEUTRAL, PK_EVIL
    old_room: int = 0
    starving: int = 0  # condition[COND_STARVING]
    dehydrated: int = 0  # condition[COND_DEHYDRATED]
    style: int = 0
    styles: int = 0
    history: str = ""  # history_buffer
    temp_history: str = Field("", exclude=True)  # temp_history_buffer: do_history's draft, never saved (KBK save.c)
    # KBK pcdata->track_dir: by a room's vnum, the way one last left it
    # (door + 1; 0: none). KBK never saves it (save.c).
    track_dir: dict[int, int] = Field(default_factory=dict, exclude=True)
    logon_time: str = ""
    # A character made at this connection: its first login is no login of
    # the log (KBK logs it as new, comm.c 2090). Never saved.
    new_here: bool = Field(False, exclude=True)
    # False: one who dies now does not look about at its recall (KBK
    # raw_kill_new's fLook; lib/fight.py raw_kill). Never saved.
    look_at_recall: bool = Field(True, exclude=True)
    # One quits by hand: the log of logins has it, not as an automatic quit.
    quit_by_hand: bool = Field(False, exclude=True)
    sitetrack: str = ""
    host: str = ""
    warrior_specs: list[int] = [0] * 8  # MAX_SPECS: weapon types
    empire_pay: int = 0
    empire_prev: int = 0
    forms: list[int] = [0] * 6  # MAX_FORM
    shifted: int = -1
    roll_time: int = 0
    zombies: list[tuple[str, int, int]] = []  # zombie_name, zombie_level, zombie_health (MAX_ZOMBIE 10)
    bounty: int = 0
    bounty_credits: int = 0
    dedication: int = 0  # DED_TWOHAND 1, DED_SHIELD 2
    wanteds: int = 0
    death_count: int = 0  # deaths since the last point of constitution lost
    age_mod: int = 0  # years this one lives less than its race may; 0: not rolled yet
    ghost: str = ""  # what it died of, for good: it is a ghost
    ghost_since: int = 0  # how many seconds it had played by then
    ghost_warned: int = 0  # the last warning of its end: so many hours were left

    def die_for_good(self, cause: str, played: int) -> None:
        """The next corpse is the last, and a ghost rises from it."""
        self.ghost, self.ghost_since, self.ghost_warned = cause, played, 0


@api.section("affect", "kbk")
class Affect(api.Section):
    """KBK merc.h struct affect_data, what stock's lacks, with init_affect's
    defaults (handler.c 1198-1217)."""

    aftype: int = 0  # AFT_SPELL 0, SKILL 1, POWER 2, MALADY 3, COMMUNE 4, INVIS 5
    name: str = ""  # its own name for `affects`; "": its skill's
    owner_name: str = ""  # who made it: whom a kill by it counts for
    affect_list_msg: str = ""  # what `affects` says it does; "": its location and modifier
    dispel_at_death: bool = True
    strippable: bool = True
    wait: int = 0
