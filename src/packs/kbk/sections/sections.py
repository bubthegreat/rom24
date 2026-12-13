"""What KBK keeps on a thing that stock does not (KBK merc.h *_index_data,
pc_data). Each field has KBK's default."""

from __future__ import annotations

from rom24 import api


@api.section("area", "kbk")
class Area(api.Section):
    builders: str = ""
    security: int = 9
    explore: bool = False  # it counts for exploration


@api.section("room", "kbk")
class Room(api.Section):
    cabal: str = ""
    progs: dict[str, str] = {}  # a trigger to the name of KBK's function


@api.section("mob", "kbk")
class Mob(api.Section):
    cabal: str = ""
    damage_percent: int = 100  # DMOD
    enhanced_percent: int = 100  # ENHA
    attacks: int = 0  # AMOD: attacks each round, besides its level's
    regen: int = 0
    quest_credits: int = 0
    specs: list[str] = []  # WSPEC: extended_flags
    ghosts: bool = False  # in its last fight only ghosts were its foes
    progs: dict[str, str] = {}


@api.section("object", "kbk")
class Object(api.Section):
    item_type: str = ""  # KBK's, where the engine has none: "skeleton", "instrument"
    restrict: list[str] = []  # who may use it: restrict_flags
    limit: int = 0  # how many may be in the game; 0: any number
    cabal: int = 0
    affects: list[list[int]] = []  # [location, modifier] of those the engine lacks (APPLY_REGENERATION and up)
    progs: dict[str, str] = {}
    ghostly: bool = False  # only a ghost can have it, and it counts toward no limit
    held: bool = False  # a living player has had it, so a ghost leaves it alone


@api.section("player", "kbk")
class Player(api.Section):
    death_count: int = 0  # deaths since the last point of constitution lost
    age_mod: int = 0  # years this one lives less than its race may; 0: not rolled yet
    ghost: str = ""  # what it died of, for good: it is a ghost
    ghost_since: int = 0  # how many seconds it had played by then
    ghost_warned: int = 0  # the last warning of its end: so many hours were left
    # KBK merc.h pc_data and char_data, for its commands (commands/cmds_info*.py).
    extitle: str = ""  # pc_data extitle: shown after the title in who
    gold_bank: int = 0  # char_data gold_bank: gold in the bank
    quest_credits: int = 0  # char_data quest_credits
    ethos: int = 0  # pc_data ethos: 1000 lawful, 0 neutral, -1000 chaotic
    induct: int = 0  # pc_data induct: a cabal's rank
    empire: int = 0  # pc_data empire: rank in the empire
    killed: list[int] = [0, 0]  # pc_data killed: PK_KILLED, MOB_KILLED
    kills: list[int] = [0, 0, 0, 0]  # pc_data kills: PK_KILLS, PK_GOOD, PK_NEUTRAL, PK_EVIL
    bounty: int = 0  # pc_data bounty: gold on its head
    newbie: bool = True  # pc_data newbie: KBK sets it when a character is made (comm.c 2541); `newbie off` and extra.c 350 clear it

    def die_for_good(self, cause: str, played: int) -> None:
        """The next corpse is the last, and a ghost rises from it."""
        self.ghost, self.ghost_since, self.ghost_warned = cause, played, 0
