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
    progs: dict[str, str] = {}


@api.section("object", "kbk")
class Object(api.Section):
    item_type: str = ""  # KBK's, where the engine has none: "skeleton", "instrument"
    restrict: list[str] = []  # who may use it: restrict_flags
    limit: int = 0  # how many may be in the game; 0: any number
    cabal: int = 0
    affects: list[list[int]] = []  # [location, modifier] of those the engine lacks (APPLY_REGENERATION and up)
    progs: dict[str, str] = {}


@api.section("player", "kbk")
class Player(api.Section):
    death_count: int = 0  # deaths since the last point of constitution lost
