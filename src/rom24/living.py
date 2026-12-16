"""The Living class: a character, a player or a mob, built from mixins for fights, groups, carrying, affects and
equipment, with the helpers to find and equip things."""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Literal, cast, override

from rom24 import (
    affects,
    const,
    environment,
    equipment,
    fight,
    game_utils,
    handler_game,
    hooks,
    immortal,
    instance,
    inventory,
    merc,
    physical,
    prog_triggers,
    tables,
    type_bypass,
)
from rom24.flags import (
    WEAR_SLOTS,
    ActFlag,
    AffectFlag,
    CommFlag,
    ExtraFlag,
    ImmFlag,
    OffFlag,
    PlrFlag,
    RoomFlag,
    WeaponFlag,
    WearFlag,
)

if TYPE_CHECKING:
    import collections
    from collections.abc import Iterable
    from typing import Protocol

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.miniboa.telnet import NannyState
    from rom24.nanny import CharDummy

    class Descriptor(Protocol):
        """The part of a connection (miniboa TelnetClient) a character reads.
        comm.py sets character, original and snoop_by on each one (stock
        descriptor_data). TelnetClient declares each of these, so every
        TelnetClient is a Descriptor."""

        # None before a name is given; nanny's CharDummy until the password
        # loads the pfile; then the character.
        character: Living | CharDummy | None
        # The immortal's own character while switched into a mob.
        original: Living | None
        snoop_by: Descriptor | None

        # The socket's file descriptor (miniboa TelnetClient sets it);
        # char_update's autosave turn reads it (stock d->descriptor).
        fileno: int

        def send(self, text: str) -> None:
            """Send text to the connection."""
            ...
        # comm.init_descriptor binds it: is the descriptor in this nanny
        # state (nanny.con_playing and the other con_* functions)?
        def is_connected(self, state: NannyState, /) -> bool:
            """True when the connection is in the given nanny state. comm.init_descriptor sets it."""
            ...

logger = logging.getLogger(__name__)


def index_affects(item: Items) -> list[handler_game.AFFECT_DATA]:
    """The index affects an object gives: pIndexData->affected while the
    object is not enchanted (stock handler.c 530, 600, 1071, 1604, 1644),
    and none once it is (affect_enchant has copied them into its own
    list)."""
    if item.enchanted:
        return []
    template = instance.item_templates.get(item.vnum)
    return list(template.affected) if template is not None else []


class Grouping:
    """The mixin for who follows and leads a character: its master, leader, pet, group number and clan."""
    # Each an instance id.
    master: int | None
    leader: int | None
    pet: int | None
    group: int | None  # an NPC's group number (stock group)
    _clan: str

    def __init__(self) -> None:
        super().__init__()
        self.master = None
        self.leader = None
        self.pet = None
        self.group = None
        self._clan = ""

    # * It is very important that this be an equivalence relation:
    # * (1) A ~ A
    # * (2) if A ~ B then B ~ A
    # * (3) if A ~ B  and B ~ C, then A ~ C
    def is_same_group(self: Living, bch: Living | None) -> bool:
        """Stock act_comm.c is_same_group: True when the two are in the same group. A missing character is in none. The
        same_group hook decides."""
        if self is None or bch is None:
            return False
        return hooks.same_group(self, bch)  # stock: each stands for its leader

    @property
    def clan(self) -> tables.clan_type:
        """The character's clan row. A clan name not in the table gives the no-clan row."""
        try:
            return tables.clan_table[self._clan]
        except KeyError:
            return tables.clan_table[""]

    @clan.setter
    def clan(self, value: str) -> None:
        if value not in tables.clan_table.keys():
            return
        self._clan = value

    def is_friend(ch: Living, victim: Living) -> bool:
        """Stock handler.c is_friend 50-91 ("friend stuff -- for NPC's
        mostly"). Stock never calls it; the port had no copy."""
        if ch.is_same_group(victim):
            return True
        if not ch.is_npc():
            return False
        if not victim.is_npc():
            return bool(cast("Npc", ch).off_flags & OffFlag.ASSIST_PLAYERS)  # Npc: is_npc() above (see Living.is_npc)
        if ch.is_affected(AffectFlag.CHARM):
            return False
        if cast("Npc", ch).off_flags & OffFlag.ASSIST_ALL:  # Npc: is_npc() above (see Living.is_npc)
            return True
        if ch.group and ch.group == victim.group:
            return True
        if cast("Npc", ch).off_flags & OffFlag.ASSIST_VNUM and cast("Npc", ch).vnum == cast("Npc", victim).vnum:  # Npc: ch and victim, is_npc() above (see Living.is_npc)
            return True
        if cast("Npc", ch).off_flags & OffFlag.ASSIST_RACE and ch.race == victim.race:  # Npc: is_npc() above (see Living.is_npc)
            return True
        if (
            cast("Npc", ch).off_flags & OffFlag.ASSIST_ALIGN  # Npc: is_npc() above (see Living.is_npc)
            and not ch.act & ActFlag.NOALIGN
            and not victim.act & ActFlag.NOALIGN
            and (
                (ch.is_good() and victim.is_good())
                or (ch.is_evil() and victim.is_evil())
                or (ch.is_neutral() and victim.is_neutral())
            )
        ):
            return True
        return False

    def is_clan(ch) -> bool:
        """Stock handler.c is_clan: True when the character is in a clan."""
        return ch.clan.name != ""

    def is_same_clan(ch, victim: Living) -> bool:
        """Stock handler.c is_same_clan: True when both are in the same clan. Members of an independent clan never
        match."""
        if ch.clan.independent:
            return False
        else:
            return ch.clan == victim.clan

    def can_loot(ch: Living, item: Items) -> bool:
        """Stock act_obj.c can_loot: True when ch may take the object. An immortal may, and so may anyone for an object
        with no owner. A named owner who is logged in blocks others, unless ch is that owner, the owner allows
        looting, or they share a group."""
        if ch.is_immortal():
            return True
        if not item.owner or item.owner is None:
            return True
        # Stock act_obj.c can_loot 68-77: str_cmp, which ignores case. The
        # walk is char_list, newest first (instance.characters reversed),
        # and the LAST match is kept: the oldest character with the name.
        owner = None
        for wch in reversed(list(instance.characters.values())):
            if wch.name.lower() == item.owner.lower():
                owner = wch
        if owner is None:
            return True
        if ch.name.lower() == owner.name.lower():
            return True
        if not owner.is_npc() and owner.act & PlrFlag.CAN_LOOT:
            return True
        if ch.is_same_group(owner):
            return True
        return False


class Fight:
    """The mixin for fighting stats: hit points, hitroll, damroll, armor, saves, wait and daze timers, immunities, and
    who the character fights."""
    _fighting: int | None  # the victim's instance id
    hitroll: int
    damroll: int
    dam_type: int
    armor: list[int]
    wimpy: int
    saving_throw: int
    timer: int
    wait: int
    daze: int
    hit: int
    max_hit: int
    imm_flags: ImmFlag
    res_flags: ImmFlag
    vuln_flags: ImmFlag

    def __init__(self) -> None:
        super().__init__()
        self._fighting = None
        self.hitroll = 0
        self.damroll = 0
        self.dam_type = 17
        self.armor = [100] * 4
        self.wimpy = 0
        self.saving_throw = 0
        self.timer = 0
        self.wait = 0
        self.daze = 0
        self.hit = 20
        self.max_hit = 20
        self.imm_flags = ImmFlag(0)
        self.res_flags = ImmFlag(0)
        self.vuln_flags = ImmFlag(0)

    @property
    def fighting(self) -> Living | None:
        """The character this one is fighting, or None."""
        return instance.characters.get(self._fighting, None)

    # Callers pass a character or None.
    @fighting.setter
    def fighting(self: Living, value: Living | int | None) -> None:
        if type(value) is int:
            value = instance.characters.get(value, None)  # Ensure fighting exists.
        if value and not isinstance(value, Fight):
            logger.error(
                "Instance fighting non combat. %s fighting %s", self.name, value.name  # ty: ignore[missing-attribute] no caller passes a non-character; one with no name raises AttributeError, as before
            )
            return
        if value:
            value = value.instance_id  # ty: ignore[missing-union-attribute] an id became a character above (type(value) is int); ty keeps int subclasses here
        if type(value) is None:
            value = None
        self._fighting = value  # None or instance_id  # ty: ignore[invalid-assignment] value is an id or None here: a character is truthy, and became its id above

    def check_immune(self: Living, dam_type: int) -> int:
        """How this character takes damage of ``dam_type``: merc.IS_IMMUNE,
        IS_RESISTANT, IS_VULNERABLE or IS_NORMAL (-1 for DAM_NONE). A pack
        may answer (hooks.immunity); stock's is stock_check_immune."""
        return hooks.immunity(self, dam_type)

    def stock_check_immune(self, dam_type: int) -> int:
        """Stock handler.c check_immune: by the flags."""
        immune = -1
        defence = merc.IS_NORMAL

        if dam_type == merc.DAM_NONE:
            return immune

        if dam_type <= 3:
            if self.imm_flags & ImmFlag.WEAPON:
                defence = merc.IS_IMMUNE
            elif self.res_flags & ImmFlag.WEAPON:
                defence = merc.IS_RESISTANT
            elif self.vuln_flags & ImmFlag.WEAPON:
                defence = merc.IS_VULNERABLE
        else:  # magical attack */
            if self.imm_flags & ImmFlag.MAGIC:
                defence = merc.IS_IMMUNE
            elif self.res_flags & ImmFlag.MAGIC:
                defence = merc.IS_RESISTANT
            elif self.vuln_flags & ImmFlag.MAGIC:
                defence = merc.IS_VULNERABLE

        bit = {
            merc.DAM_BASH: ImmFlag.BASH,
            merc.DAM_PIERCE: ImmFlag.PIERCE,
            merc.DAM_SLASH: ImmFlag.SLASH,
            merc.DAM_FIRE: ImmFlag.FIRE,
            merc.DAM_COLD: ImmFlag.COLD,
            merc.DAM_LIGHTNING: ImmFlag.LIGHTNING,
            merc.DAM_ACID: ImmFlag.ACID,
            merc.DAM_POISON: ImmFlag.POISON,
            merc.DAM_NEGATIVE: ImmFlag.NEGATIVE,
            merc.DAM_HOLY: ImmFlag.HOLY,
            merc.DAM_ENERGY: ImmFlag.ENERGY,
            merc.DAM_MENTAL: ImmFlag.MENTAL,
            merc.DAM_DISEASE: ImmFlag.DISEASE,
            merc.DAM_DROWNING: ImmFlag.DROWNING,
            merc.DAM_LIGHT: ImmFlag.LIGHT,
            merc.DAM_CHARM: ImmFlag.CHARM,
            merc.DAM_SOUND: ImmFlag.SOUND,
        }

        if dam_type not in bit:
            return defence
        bit = bit[dam_type]

        # Stock handler.c check_immune 308-325: the IS_VULNERABLE `else`
        # belongs to the vuln branch. It sat on the outer chain, so a
        # character with no flag for the type was IS_VULNERABLE to it.
        if self.imm_flags & bit:
            immune = merc.IS_IMMUNE
        elif self.res_flags & bit and immune != merc.IS_IMMUNE:
            immune = merc.IS_RESISTANT
        elif self.vuln_flags & bit:
            if immune == merc.IS_IMMUNE:
                immune = merc.IS_RESISTANT
            elif immune == merc.IS_RESISTANT:
                immune = merc.IS_NORMAL
            else:
                immune = merc.IS_VULNERABLE

        if immune == -1:
            return defence
        else:
            return immune
            # * Retrieve a character's trusted level for permission checking.


class Communication:
    """The mixin for talk settings: the comm flags and who a character last got a tell from."""
    # 0 at first; then a character (do_tell, do_give, do_buy) or None
    # (do_invis, extract_char).
    reply: Living | int | None
    comm: CommFlag

    def __init__(self) -> None:
        super().__init__()
        self.reply = 0
        self.comm = CommFlag(CommFlag.COMBINE | CommFlag.PROMPT)


class Living(
    immortal.Immortal,
    Fight,
    Grouping,
    physical.Physical,
    environment.Environment,
    affects.Affects,
    Communication,
    inventory.Inventory,
    instance.Instancer,
    type_bypass.ObjectType,
    equipment.Equipment,
):
    """A character in the world, player or mob: stats, position, carried and worn things, affects, group and fight
    state. Pc and Npc extend it."""
    id: int
    version: int
    level: int
    act: ActFlag | PlrFlag  # a mob's, or a player's
    _race: str
    _guild: str | None
    sex: int
    perm_stat: list[int]
    mod_stat: list[int]
    mana: int
    max_mana: int
    move: int
    max_move: int
    gold: int
    silver: int
    exp: int
    position: int
    alignment: int
    slots: equipment.Equipped
    # One's own name, the name of one's file; "": ``name``. ``name`` is the
    # name others see and call one by. A pack may give a character another
    # for a while (a disguise) and keep its own here. Stock never does.
    _true_name: str = ""

    @property
    def true_name(self) -> str:
        """One's own name, whatever others see (``name``): the name of one's
        file and of one's connection."""
        return self._true_name or self.name

    @true_name.setter
    def true_name(self, value: str) -> None:
        self._true_name = value

    if TYPE_CHECKING:
        # Pc and Npc each define these.
        def instance_destructor(self) -> None:
            """Remove the character from the world's instance tables."""
            ...
        def interpret(self, argument: str) -> None:
            """Run a typed line as this character's command."""
            ...

        # Lines per page (page_to_char): a Pc's own (scroll), an Npc's
        # PAGELEN (handler_npc's class attribute, for a switched mob).
        lines: int

        # Commands: interp.cmd_type puts each one on Living when its pack
        # registers it (the core pack's do_*.py).
        def do_affects(self, argument: str) -> None:
            """Stock act_info.c do_affects: show the spells and effects on you, with how long each lasts."""
            ...
        def do_backstab(self, argument: str) -> None:
            """Stock fight.c do_backstab: stab a target that is not fighting for heavy damage, with a dagger-class
            weapon."""
            ...
        def do_bash(self, argument: str) -> None:
            """Stock fight.c do_bash: slam into your opponent to knock it down and stun it for a moment."""
            ...
        def do_berserk(self, argument: str) -> None:
            """Stock fight.c do_berserk: work yourself into a rage: heal a little and gain hit and damage bonuses for a
            time."""
            ...
        def do_close(self, argument: str) -> None:
            """Stock act_move.c do_close: close a door or a container."""
            ...
        def do_dirt(self, argument: str) -> None:
            """Stock fight.c do_dirt: kick dirt in your opponent's eyes to blind it."""
            ...
        def do_disarm(self, argument: str) -> None:
            """Stock fight.c do_disarm: knock your opponent's wielded weapon out of its hands."""
            ...
        def do_echo(self, argument: str) -> None:
            """Stock act_wiz.c do_echo: immortal: show a message to everyone in the game, without a name on it."""
            ...
        def do_emote(self, argument: str) -> None:
            """Stock act_comm.c do_emote: show an action of yours to everyone in the room."""
            ...
        def do_delete(self, argument: str) -> None:
            """Stock act_comm.c do_delete: delete your own character for good, after a second confirming command."""
            ...
        def do_enter(self, argument: str) -> None:
            """Stock act_enter.c do_enter: step into a portal or an enterable object."""
            ...
        def do_exits(self, argument: str) -> None:
            """Stock act_info.c do_exits: list the exits of the room you are in."""
            ...
        def do_flee(self, argument: str) -> None:
            """Stock fight.c do_flee: try to run out of a fight through a random exit, losing some experience."""
            ...
        def do_get(self, argument: str) -> None:
            """Stock act_obj.c do_get: pick up an object from the floor or take it out of a container."""
            ...
        def do_give(self, argument: str) -> None:
            """Stock act_obj.c do_give: hand an object or coins to another character."""
            ...
        def do_groups(self, argument: str) -> None:
            """Stock skills.c do_groups: show the skill groups you have or may buy."""
            ...
        def do_help(self, argument: str) -> None:
            """Stock act_info.c do_help: show the help entry for a keyword."""
            ...
        def do_kick(self, argument: str) -> None:
            """Stock fight.c do_kick: kick your opponent for damage."""
            ...
        def do_load(self, argument: str) -> None:
            """Stock act_wiz.c do_load: immortal: create a mob or an object, by its vnum."""
            ...
        def do_look(self, argument: str) -> None:
            """Stock act_info.c do_look: look at the room, a character, an object or in a container."""
            ...
        def do_mfind(self, argument: str) -> None:
            """Stock act_wiz.c do_mfind: immortal: list the mob templates whose name matches."""
            ...
        def do_mload(self, argument: str) -> None:
            """Stock act_wiz.c do_mload: immortal: create a mob in your room from a template vnum."""
            ...
        def do_mset(self, argument: str) -> None:
            """Stock act_wiz.c do_mset: immortal: change a stat or field of a character."""
            ...
        def do_mstat(self, argument: str) -> None:
            """Stock act_wiz.c do_mstat: immortal: show every stat of a character."""
            ...
        def do_murder(self, argument: str) -> None:
            """Stock fight.c do_murder: attack a character on purpose, even a player."""
            ...
        def do_ofind(self, argument: str) -> None:
            """Stock act_wiz.c do_ofind: immortal: list the object templates whose name matches."""
            ...
        def do_oload(self, argument: str) -> None:
            """Stock act_wiz.c do_oload: immortal: create an object from a template vnum, at a level."""
            ...
        def do_open(self, argument: str) -> None:
            """Stock act_move.c do_open: open a door or a container."""
            ...
        def do_oset(self, argument: str) -> None:
            """Stock act_wiz.c do_oset: immortal: change a field of an object."""
            ...
        def do_ostat(self, argument: str) -> None:
            """Stock act_wiz.c do_ostat: immortal: show every stat of an object."""
            ...
        def do_outfit(self, argument: str) -> None:
            """Stock act_wiz.c do_outfit: give a new character its basic starting gear."""
            ...
        def do_play(self, argument: str) -> None:
            """Stock music.c do_play: put a song in a jukebox in the room, or list its songs."""
            ...
        def do_quit(self, argument: str) -> None:
            """Stock act_comm.c do_quit: save and leave the game; not allowed in a fight."""
            ...
        def do_recall(self, argument: str) -> None:
            """Stock act_move.c do_recall: pray to go back to the recall room, which can fail or cost movement."""
            ...
        def do_return(self, argument: str) -> None:
            """Stock act_wiz.c do_return: give up the mob you switched into and go back to your own body."""
            ...
        def do_rstat(self, argument: str) -> None:
            """Stock act_wiz.c do_rstat: immortal: show every stat of a room."""
            ...
        def do_sacrifice(self, argument: str) -> None:
            """Stock act_obj.c do_sacrifice: offer an object on the floor to the gods for a little silver."""
            ...
        def do_say(self, argument: str) -> None:
            """Stock act_comm.c do_say: speak to everyone in the room."""
            ...
        def do_scan(self, argument: str) -> None:
            """Stock scan.c do_scan: look at the characters in the rooms around you."""
            ...
        def do_set(self, argument: str) -> None:
            """Stock act_wiz.c do_set: immortal: set a field of a character, skill, object or room."""
            ...
        def do_skills(self, argument: str) -> None:
            """Stock skills.c do_skills: list the skills and spells you have, by level."""
            ...
        def do_slookup(self, argument: str) -> None:
            """Stock act_wiz.c do_slookup: immortal: show a skill or spell's table data."""
            ...
        def do_split(self, argument: str) -> None:
            """Stock act_comm.c do_split: share gold and silver with the others in your group."""
            ...
        def do_sset(self, argument: str) -> None:
            """Stock act_wiz.c do_sset: immortal: set a character's skill percentage."""
            ...
        def do_stand(self, argument: str) -> None:
            """Stock act_move.c do_stand: stand up from sleeping, resting or sitting."""
            ...
        def do_string(self, argument: str) -> None:
            """Stock act_wiz.c do_string: immortal: change a text field of a character or object."""
            ...
        def do_transfer(self, argument: str) -> None:
            """Stock act_wiz.c do_transfer: immortal: move a character or everyone to a room."""
            ...
        def do_trip(self, argument: str) -> None:
            """Stock fight.c do_trip: trip your opponent so it falls and loses a round."""
            ...
        def do_unread(self, argument: str) -> None:
            """Stock note.c do_unread: list the note boards that hold notes you have not read."""
            ...
        def do_wake(self, argument: str) -> None:
            """Stock act_move.c do_wake: wake yourself, or another sleeping character."""
            ...
        def do_yell(self, argument: str) -> None:
            """Stock act_comm.c do_yell: shout to everyone in the area."""
            ...

    def __init__(self) -> None:
        super().__init__()
        self.is_living = True
        self.id = 0
        self.version = 5
        self.level = 0
        self.act = PlrFlag(PlrFlag.NOSUMMON)
        self._race = "human"
        self._guild = None
        self.sex = 0
        self.level = 0
        # stats */
        self.perm_stat = [13] * merc.MAX_STATS
        self.mod_stat = [0] * merc.MAX_STATS
        self.mana = 100
        self.max_mana = 100
        self.move = 100
        self.max_move = 100
        self.gold = 0
        self.silver = 0
        self.exp = 0
        self.position = 0
        self.alignment = 0
        self.desc = None
        self.slots = equipment.Equipped()

    @property
    def equipped(self) -> collections.OrderedDict[str, int | None]:
        """The worn slots, each mapped to the id of the object in it, or None when it is empty."""
        return self.slots._equipped

    @property
    def race(self) -> const.Race:
        """The character's race row. An unknown race name gives human."""
        try:
            return const.race_table[self._race]
        except KeyError:
            return const.race_table["human"]

    @race.setter
    def race(self, value: const.Race | str) -> None:
        if isinstance(value, const.Race):
            self._race = value.name
        elif value in const.race_table:
            self._race = value

    @property
    def guild(self) -> const.Guild | None:
        """None for a mob. One whose pack is off plays as the first class, as a
        race that is gone plays as a human; the player's file keeps both."""
        if self._guild is None:
            return None
        return const.guild_table.get(self._guild) or const.first_guild()

    @guild.setter
    def guild(self, value: const.Guild | str | None) -> None:
        if isinstance(value, const.Guild):
            self._guild = value.name
        else:
            self._guild = value

    @override
    def get(self, instance_object: Items) -> Items | None:
        if instance_object.is_item and instance_object.instance_id in self.inventory:
            # Stock obj_from_char: a worn object is unequipped as it leaves.
            if instance_object.equipped_to:
                self.raw_unequip(instance_object)
            self.inventory.remove(instance_object.instance_id)
            self.carry_number -= instance_object.get_number()
            self.carry_weight -= instance_object.get_weight()
            instance_object.environment = None
            return instance_object
        elif (
            instance_object.is_item
            and instance_object.instance_id in self.equipped.values()
        ):
            raise KeyError(
                "Item is in equipped dict, not inventory! %d"
                % instance_object.instance_id
            )
        else:
            if not instance_object.is_item:
                raise TypeError(
                    "Non-item object attempted "
                    "to be removed from character object - %s" % type(instance_object)
                )

    @override
    def put(self, instance_object: Items) -> Items:
        # if instance_object.is_item:
        # Stock obj_to_char (handler.c) prepends to ch->carrying: the
        # newest item is first.
        self.inventory.insert(0, instance_object.instance_id)  # ty: ignore[invalid-argument-type] a live object has an id; only a template has None, and no template is put anywhere
        instance_object.environment = self.instance_id
        if instance_object.instance_id not in self.equipped.values():
            self.carry_number += instance_object.get_number()
            self.carry_weight += instance_object.get_weight()
            hooks.carried(self, instance_object)
            return instance_object
        else:
            raise KeyError(
                "Item is in equipped dict, run, screaming! %d"
                % instance_object.instance_id
            )

    def send(self, pstr: str) -> None:
        """Send text to the character. This base version does nothing; a character with a connection gets its own."""
        pass

    @override
    def is_npc(self) -> int:
        """The ACT_IS_NPC bit: 1 or 0.

        The invariant: ACT_IS_NPC is set if and only if the character is an
        Npc. So after an is_npc() or is_pc test, code reads the class's own
        attributes through cast("Npc", ch) or cast("Pc", ch). The evidence
        (wave 7 Task 9 review):
        - Every mob template has the bit: all 986 in src/areas/*/mobiles.json
          (checked by script).
        - An Npc is made only from a template (object_creator.create_mobile)
          or by from_json from a saved Npc.
        - Pc.__init__ clears the bit (`self.is_pc = True`).
        - nanny.PfileView rejects a pfile whose act holds the bit.
        - The "npc" flag is not settable (flags.is_settable),
          so do_flags never clears it from an Npc.
        - do_flags never sets it on a Pc. Stock do_flag (flags.c 223-239)
          sets an unset bit that is not settable, so stock's
          `flag char <player> plr + npc` gives a Pc the bit; the port
          refuses that one bit (wave 7 Task 15).
        """
        return self.act & ActFlag.NPC

    def is_old_mob(self) -> bool:
        """Stock handler.c is_old_mob 342-349: FALSE with no pIndexData (a
        PC) or a new-format index, TRUE otherwise. Stock never calls it."""
        if not self.is_npc():
            return False
        template = instance.npc_templates.get(cast("Npc", self).vnum)  # Npc: is_npc() above (see Living.is_npc)
        if template is None:
            return False
        return not template.new_format

    @property
    def is_pc(self) -> bool:
        """True for a player, False for a mob."""
        return not self.act & ActFlag.NPC

    @is_pc.setter
    def is_pc(self, val: bool) -> None:
        if val is True:
            self.act &= ~ActFlag.NPC
        elif val is False:
            self.act |= ActFlag.NPC
        else:
            raise ValueError(
                f"Invalid bit set for is_pc: {val}.  Values can only be true or false."
            )

    def is_good(self) -> bool:
        """Stock IS_GOOD: True when the alignment_side hook says "good"."""
        return hooks.alignment_side(self) == "good"

    def is_evil(self) -> bool:
        """Stock IS_EVIL: True when the alignment_side hook says "evil"."""
        return hooks.alignment_side(self) == "evil"

    def is_neutral(self) -> bool:
        """Stock IS_NEUTRAL: True when the alignment_side hook says "neutral"."""
        return hooks.alignment_side(self) == "neutral"

    def is_awake(self) -> bool:
        """Stock IS_AWAKE: True when the position is above sleeping."""
        return self.position > merc.POS_SLEEPING

    def check_blind(self) -> bool:
        """Stock act_info.c check_blind: True when the character can see. A blind one is told "You can't see a thing!"
        and gets False. A holylight player always sees."""
        if not self.is_npc() and self.act & PlrFlag.HOLYLIGHT:
            return True

        if self.is_affected(AffectFlag.BLIND):
            self.send("You can't see a thing!\n\r")
            return False
        return True

    # /* command for retrieving stats */
    def stat(self, stat: int) -> int:
        """Stock handler.c get_curr_stat: the stat's permanent value plus its modifier, held between 3 and the cap. The
        cap is 25 for a mob or an immortal, else the race's cap for the stat."""
        stat_max = 0
        if self.is_npc() or self.level > merc.LEVEL_IMMORTAL:
            stat_max = 25
        else:
            prime = self.guild.attr_prime == stat  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            stat_max = min(const.pc_race_table[self.race.name].stat_cap(stat, prime), 25)
        return max(3, min(self.perm_stat[stat] + self.mod_stat[stat], stat_max))

    # command for returning max training score
    def get_max_train(self, stat: int) -> int:
        """Stock handler.c get_max_train: the highest value training can raise this stat to. 25 for a mob or an
        immortal, else the race's cap, at most 25."""
        # Stock handler.c get_max_train 753-771 takes any character: a mob
        # (or an immortal) gets 25 (757-758).
        if self.is_npc() or self.level > merc.LEVEL_IMMORTAL:
            return 25
        prime = self.guild.attr_prime == stat  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        return min(const.pc_race_table[self.race.name].train_cap(stat, prime), 25)

    def fix_sex(self) -> None:
        """Stock comm.c fix_sex (2425-2429): a sex outside 0-2 goes back to
        0 for an NPC or the true sex for a player. Stock never calls it."""
        if self.sex < 0 or self.sex > 2:
            self.sex = 0 if self.is_npc() else self.true_sex

    def exp_per_level(self, points: int) -> int:
        """Stock skills.c exp_per_level: experience needed per level, from the creation points taken and the race and
        class multiplier. A mob gets 1000."""
        if self.is_npc():
            return 1000
        guild = cast("const.Guild", self.guild)  # a Pc has one once creation chose it (nanny CON_GET_NEW_CLASS)
        expl = 1000
        inc = 500

        if points < 40:
            # Stock skills.c 633-635: 1000 * (class_mult ? class_mult/100 :
            # 1), the integer division first (an elf cleric's 125 gives 1).
            class_mult = const.pc_race_table[self.race.name].exp_mult(guild)
            return 1000 * (game_utils.c_div(class_mult, 100) if class_mult else 1)
        # processing */
        points -= 40

        while points > 9:
            expl += inc
            points -= 10
            if points > 9:
                expl += inc
                inc *= 2
                points -= 10
        expl += game_utils.c_div(points * inc, 10)
        return (
            game_utils.c_div(
                expl * const.pc_race_table[self.race.name].exp_mult(guild), 100
            )
        )

    def reset(self) -> None:
        """Stock handler.c reset_char: for a player, rebuild the stats from the base values. Strip the worn gear's
        effects the first time, then add back each worn item's and each spell's affect. A mob is left alone."""
        if self.is_npc():
            return

        if (
            self.perm_hit == 0
            or self.perm_mana == 0
            or self.perm_move == 0
            or self.last_level == 0
        ):
            # do a FULL reset */
            for loc in self.equipped.keys():
                item = self.get_eq(loc)
                if not item:
                    continue
                # Stock handler.c reset_char 530-559: the index's affects
                # while the object is not enchanted (only this loop repairs
                # sex), then the object's own affects.
                own = [(af, False) for af in item.affected]
                for af, index in [(af, True) for af in index_affects(item)] + own:
                    mod = af.modifier
                    if af.location == merc.APPLY_SEX:
                        self.sex -= mod
                        if index and (self.sex < 0 or self.sex > 2):
                            self.sex = 0 if self.is_npc() else self.true_sex
                    elif af.location == merc.APPLY_MANA:
                        self.max_mana -= mod
                    elif af.location == merc.APPLY_HIT:
                        self.max_hit -= mod
                    elif af.location == merc.APPLY_MOVE:
                        self.max_move -= mod
            # now reset the permanent stats */
            self.perm_hit = self.max_hit
            self.perm_mana = self.max_mana
            self.perm_move = self.max_move
            self.last_level = game_utils.c_div(cast("Pc", self).played, 3600)  # Pc: is_npc() returned above (see Living.is_npc)
            if self.true_sex < 0 or self.true_sex > 2:
                if 0 < self.sex < 3:
                    self.true_sex = self.sex
                else:
                    self.true_sex = 0

        # now restore the character to his/her true condition */
        for stat in range(merc.MAX_STATS):
            self.mod_stat[stat] = 0

        if self.true_sex < 0 or self.true_sex > 2:
            self.true_sex = 0
        self.sex = self.true_sex
        self.max_hit = self.perm_hit
        self.max_mana = self.perm_mana
        self.max_move = self.perm_move

        for i in range(4):
            self.armor[i] = 100

        self.hitroll = 0
        self.damroll = 0
        self.saving_throw = 0

        # now start adding back the effects */
        for loc in self.equipped.keys():
            item = self.get_eq(loc)
            if not item:
                continue
            for i in range(4):
                self.armor[i] -= item.apply_ac(i)
            # Stock handler.c reset_char 600-655: the index's affects while
            # the object is not enchanted, then its own affects.
            for af in index_affects(item) + list(item.affected):
                mod = af.modifier
                if af.location == merc.APPLY_STR:
                    self.mod_stat[merc.STAT_STR] += mod
                elif af.location == merc.APPLY_DEX:
                    self.mod_stat[merc.STAT_DEX] += mod
                elif af.location == merc.APPLY_INT:
                    self.mod_stat[merc.STAT_INT] += mod
                elif af.location == merc.APPLY_WIS:
                    self.mod_stat[merc.STAT_WIS] += mod
                elif af.location == merc.APPLY_CON:
                    self.mod_stat[merc.STAT_CON] += mod
                elif af.location == merc.APPLY_SEX:
                    self.sex += mod
                elif af.location == merc.APPLY_MANA:
                    self.max_mana += mod
                elif af.location == merc.APPLY_HIT:
                    self.max_hit += mod
                elif af.location == merc.APPLY_MOVE:
                    self.max_move += mod
                elif af.location == merc.APPLY_AC:
                    self.armor = [i + mod for i in self.armor]
                elif af.location == merc.APPLY_HITROLL:
                    self.hitroll += mod
                elif af.location == merc.APPLY_DAMROLL:
                    self.damroll += mod
                elif af.location == merc.APPLY_SAVES:
                    self.saving_throw += mod
                elif af.location == merc.APPLY_SAVING_ROD:
                    self.saving_throw += mod
                elif af.location == merc.APPLY_SAVING_PETRI:
                    self.saving_throw += mod
                elif af.location == merc.APPLY_SAVING_BREATH:
                    self.saving_throw += mod
                elif af.location == merc.APPLY_SAVING_SPELL:
                    self.saving_throw += mod

        # now add back spell effects */
        for af in self.affected:
            mod = af.modifier
            if af.location == merc.APPLY_STR:
                self.mod_stat[merc.STAT_STR] += mod
            elif af.location == merc.APPLY_DEX:
                self.mod_stat[merc.STAT_DEX] += mod
            elif af.location == merc.APPLY_INT:
                self.mod_stat[merc.STAT_INT] += mod
            elif af.location == merc.APPLY_WIS:
                self.mod_stat[merc.STAT_WIS] += mod
            elif af.location == merc.APPLY_CON:
                self.mod_stat[merc.STAT_CON] += mod
            elif af.location == merc.APPLY_SEX:
                self.sex += mod
            elif af.location == merc.APPLY_MANA:
                self.max_mana += mod
            elif af.location == merc.APPLY_HIT:
                self.max_hit += mod
            elif af.location == merc.APPLY_MOVE:
                self.max_move += mod
            elif af.location == merc.APPLY_AC:
                self.armor = [i + mod for i in self.armor]
            elif af.location == merc.APPLY_HITROLL:
                self.hitroll += mod
            elif af.location == merc.APPLY_DAMROLL:
                self.damroll += mod
            elif af.location == merc.APPLY_SAVES:
                self.saving_throw += mod
            elif af.location == merc.APPLY_SAVING_ROD:
                self.saving_throw += mod
            elif af.location == merc.APPLY_SAVING_PETRI:
                self.saving_throw += mod
            elif af.location == merc.APPLY_SAVING_BREATH:
                self.saving_throw += mod
            elif af.location == merc.APPLY_SAVING_SPELL:
                self.saving_throw += mod
        # make sure sex is RIGHT!!!! */
        if self.sex < 0 or self.sex > 2:
            self.sex = self.true_sex

    # * True if char can see victim.
    def can_see(self, victim: Living) -> bool:
        """Whether this one can see ``victim`` (a character or its id): the
        hook sees, whose stock answer is stock_can_see."""
        if type(victim) is int:
            victim = instance.characters[victim]
        return hooks.sees(self, victim)

    def stock_can_see(self, victim: Living) -> bool:
        """Stock handler.c can_see 2440-2488."""
        # RT changed so that WIZ_INVIS has levels */
        if self == victim:
            return True
        if self.trust < victim.invis_level:
            return False
        if self.trust < victim.incog_level and self.in_room != victim.in_room:
            return False
        if (not self.is_npc() and self.act & PlrFlag.HOLYLIGHT) or (
            self.is_npc() and self.is_immortal()
        ):
            return True
        if self.is_affected(AffectFlag.BLIND):
            return False
        if self.in_room.is_dark() and not self.is_affected(AffectFlag.INFRARED):  # ty: ignore[missing-union-attribute] a viewer in no room raises AttributeError here, as before: stock can_see (handler.c 2460) passes the NULL in_room to room_is_dark (handler.c 2356), which dereferences it
            return False
        if victim.is_affected(AffectFlag.INVISIBLE) and not self.is_affected(
            AffectFlag.DETECT_INVIS
        ):
            return False
        # sneaking */

        if (
            victim.is_affected(AffectFlag.SNEAK)
            and not self.is_affected(AffectFlag.DETECT_HIDDEN)
            and victim.fighting is None
        ):
            chance = victim.get_skill("sneak")
            chance += game_utils.c_div(victim.stat(merc.STAT_DEX) * 3, 2)
            chance -= self.stat(merc.STAT_INT) * 2
            chance -= self.level - game_utils.c_div(victim.level * 3, 2)

            if game_utils.number_percent() < chance:
                return False

        if (
            victim.is_affected(AffectFlag.HIDE)
            and not self.is_affected(AffectFlag.DETECT_HIDDEN)
            and victim.fighting is None
        ):
            return False

        return True

    # * True if char can see obj.
    def can_see_item(self, item: Items | int | None) -> bool:
        """Whether this one can see ``item`` (an object or its id): the hook
        sees_object, whose stock answer is stock_can_see_item. A holylight
        viewer is the answer's to judge too (stock's sees everything)."""
        if type(item) is int:
            item = instance.items.get(item, None)
            # Stock can_see_obj takes the object itself (handler.c 2495), so
            # it has no lookup to miss. Reading .flags on None raised this
            # same error; no caller passes an id with no live item.
            if item is None:
                raise AttributeError("can_see_item: no live item for that id")
        if item is None:  # no caller passes one; stock reads obj->extra_flags of NULL
            raise AttributeError("can_see_item: no item")
        return hooks.sees_object(self, cast("Items", item))  # an id became its object above (ty does not narrow type() ==)

    def stock_can_see_item(self, item: Items) -> bool:
        """Stock handler.c can_see_obj 2495-2520."""
        if not self.is_npc() and self.act & PlrFlag.HOLYLIGHT:
            return True
        if item.extra_flags & ExtraFlag.VIS_DEATH:
            return False
        if self.is_affected(AffectFlag.BLIND) and item.item_type != merc.ITEM_POTION:
            return False
        if item.item_type == merc.ITEM_LIGHT and item.value[2] != 0:
            return True
        if item.extra_flags & ExtraFlag.INVIS and not self.is_affected(AffectFlag.DETECT_INVIS):
            return False
        if item.extra_flags & ExtraFlag.GLOW:
            return True
        if self.in_room.is_dark() and not self.is_affected(AffectFlag.DARK_VISION):  # ty: ignore[missing-union-attribute] a viewer in no room raises AttributeError here, as before: stock can_see_obj (handler.c 2516) passes the NULL in_room to room_is_dark (handler.c 2356), which dereferences it
            return False
        return True

    def can_see_room(self, room_id: Room | int | None) -> bool:
        """Stock handler.c can_see_room 2411-2433. IMP_ONLY is tested
        first and needs get_trust == MAX_LEVEL even for an immortal; the
        port returned True for any immortal before testing it."""
        if not room_id:
            return False
        # Only a Room sets is_room.
        room = cast("Room", room_id) if getattr(room_id, "is_room", False) else instance.rooms.get(room_id)
        if not room:
            logger.error("No room found for room_id: %s", room_id)
            return False
        if (
            room.room_flags & RoomFlag.IMP_ONLY
            and self.trust < merc.MAX_LEVEL
        ):
            return False
        if (
            room.room_flags & RoomFlag.GODS_ONLY
            and not self.is_immortal()
        ):
            return False
        if (
            room.room_flags & RoomFlag.HEROES_ONLY
            and not self.is_immortal()
        ):
            return False
        if (
            room.room_flags & RoomFlag.NEWBIES_ONLY
            and self.level > 5
            and not self.is_immortal()
        ):
            return False
        if not self.is_immortal() and room.clan and self.clan != room.clan:
            return False
        return not hooks.refusal(self, "enter", room)

    # Extract a char from the world.
    def extract(self, fPull: bool) -> None:
        """Stock handler.c extract_char: take the character out of play. It stops fights, extracts the carried objects
        (a hook may keep some), leaves the room and forgets replies to it. With fPull False the character is only
        moved to its clan hall room; with True it is destroyed."""
        if not self.in_room:
            logger.warning("Character being extracted is not in a room.")

        hooks.followers_at_extract(self, fPull)
        fight.stop_fighting(self, True)

        # Stock extract_char: extract each carried object once. A worn item
        # is carried too, and leaving the inventory unequips it.
        for item_id in self.inventory[:]:
            # A character carries only objects, and an id is never reused.
            item = cast("Items | None", instance.global_instances.get(item_id))
            if item is None:
                # A stale id: no live object answers to it any more (eg. a
                # pfile that still lists an id whose save file is gone).
                # Stock has no equivalent - a live char's carrying list only
                # ever holds real OBJ_DATA pointers. Skip it and keep going.
                logger.warning(
                    "Living.extract: %s's item %d is not a live object; skipping.",
                    self.name,
                    item_id,
                )
                continue
            if hooks.kept_at_extract(self, item, fPull):
                continue
            item.extract()

        if self.in_room:
            self.in_room.get(self)

        # Death room is set in the clan table now
        if not fPull:
            room_id = instance.instances_by_room[self.clan.hall][0]
            room = instance.rooms[room_id]
            if self.in_room:
                self.in_room.get(self)
                room.put(self)
            else:
                room.put(self)
            return

        if self.desc and self.desc.original:
            self.do_return("")
            self.desc = None

        # Stock handler.c extract_char 1971-1975: every character in
        # char_list, mobs too (the port cleared players only).
        for wch in list(instance.characters.values()):
            if wch.reply == self:
                wch.reply = None

        if self.instance_id not in instance.characters:
            logger.error("Extract_char: char not found.")
            return

        self.instance_destructor()
        if self.desc:
            self.desc.character = None

        return

    # * Find a char in the room.
    def get_char_room(ch, argument: str) -> Living | None:
        """Stock handler.c get_char_room: the Nth visible character in the room whose name matches the argument
        ("2.bob"). "self" means this character."""
        # Stock handler.c get_char_room: count only can_see() matches, in
        # room order, returning on the Nth one (`if (++count == number)
        # return rch;`). The port built the full name-match list first and
        # indexed into it, checking can_see only on the one it picked --
        # one invisible match at that index hid every visible one. This
        # loop also makes 0.x/negative numbers return None for free: count
        # starts at 1 and only climbs, so it can never equal <= 0.
        number, word = game_utils.number_argument(argument)
        word = word.lower()
        if word == "self":
            return ch
        count = 0
        for rch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock get_char_room (handler.c 2023) dereferences the NULL in_room
            rch = instance.characters[rch_id]
            if not ch.can_see(rch) or not game_utils.is_name(word, rch.name):
                continue
            count += 1
            if count == number:
                return rch
        return None

    # * Find a char in the world.
    def get_char_world(ch, argument: str) -> Living | None:
        """Stock handler.c get_char_world: a character in the room if one matches, else the Nth visible character in
        the world, newest first."""
        # Stock handler.c get_char_world 2040-2062: same count-only-visible-
        # matches rule as get_char_room, over char_list, which is newest
        # first: create_mobile and the nanny prepend, and
        # instance.characters keeps insertion order, so walk it reversed.
        # The port walked sorted ids, oldest first.
        wch = ch.get_char_room(argument)
        if wch:
            return wch
        number, arg = game_utils.number_argument(argument)
        arg = arg.lower()
        count = 0
        for candidate in reversed(list(instance.characters.values())):
            if (
                candidate.in_room is None
                or not ch.can_see(candidate)
                or not game_utils.is_name(arg, candidate.name)
            ):
                continue
            count += 1
            if count == number:
                return candidate
        return None

    # * Find an obj in a list.
    def get_item_list(ch, argument: str, contents: Iterable[int]) -> Items | None:
        """Stock handler.c get_obj_list: the Nth visible object in the given ids whose name matches."""
        # Stock handler.c get_obj_list: `if (can_see_obj(ch,obj) &&
        # is_name(arg,obj->name)) { if (++count==number) return obj; }` --
        # count only visible matches, in list order. The port built the
        # full name-match list (ignoring visibility) and indexed into it
        # with can_see_item checked only on the chosen one: an invisible
        # match ahead of it both hid a real match (can_see_item False ->
        # None, even though a visible one exists) and, with `0.x`,
        # returned the LAST name match instead of None (Python's [-1]).
        number, arg = game_utils.number_argument(argument)
        arg = arg.lower()
        count = 0
        for item_id in contents:
            item = instance.items[item_id]
            if not ch.can_see_item(item) or not game_utils.is_name(arg, item.name):
                continue
            count += 1
            if count == number:
                return item
        return None

    # * Find an obj in player's inventory.
    def get_item_carry(ch, argument: str, viewer: Living) -> Items | None:
        """Stock handler.c get_obj_carry: the Nth object this character carries (not worn) that the viewer can see and
        whose name matches."""
        number, arg = game_utils.number_argument(argument)
        count = 0
        for item_id in ch.items:
            item = instance.items[item_id]
            if (
                not item.equipped_to
                and viewer.can_see_item(item)
                and game_utils.is_name(arg, item.name.lower())
            ):
                count += 1
                if count == number:
                    return item
        return None

    # * Find an obj in player's equipment.
    def get_item_wear(ch, argument: str) -> Items | None:
        """Stock handler.c get_obj_wear: the Nth worn object that this character can see and whose name matches."""
        # Stock handler.c get_obj_wear walks ch->carrying (newest first) and
        # counts only worn (wear_loc != WEAR_NONE), visible, name-matching
        # items: `if (++count == number) return obj;`. The port walked the
        # equipped dict in slot order instead, so of two worn rings it took
        # the left-finger one, not the newest.
        number, arg = game_utils.number_argument(argument)
        arg = arg.lower()
        worn = {item_id for item_id in ch.equipped.values() if item_id}
        count = 0
        for item_id in ch.items:
            if item_id not in worn:
                continue
            item = instance.items[item_id]
            if not ch.can_see_item(item) or not game_utils.is_name(arg, item.name):
                continue
            count += 1
            if count == number:
                return item
        return None

    # * Find an obj in the room or in inventory.
    def get_item_here(ch, argument: str) -> Items | None:
        """Stock handler.c get_obj_here: an object in the room, then one carried, then one worn, whose name matches.
        None when there is none."""
        item = ch.get_item_list(argument, ch.in_room.items)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock get_obj_here (handler.c 2173) dereferences the NULL in_room
        if item:
            return item
        item = ch.get_item_carry(argument, ch)
        if item:
            return item
        item = ch.get_item_wear(argument)
        if item:
            return item
        return None

    # * Find an obj in the world.
    def get_item_world(ch, argument: str) -> Items | None:
        """Stock handler.c get_obj_world: an object here if one matches, else the Nth visible object in the world,
        newest first."""
        # Stock handler.c get_obj_world 2191-2213: same count-only-visible-
        # matches rule as get_obj_list, over object_list, which is newest
        # first (create_object prepends); instance.items keeps insertion
        # order, so walk it reversed. The port walked sorted ids.
        item = ch.get_item_here(argument)
        if item:
            return item
        number, arg = game_utils.number_argument(argument)
        arg = arg.lower()
        count = 0
        for candidate in reversed(list(instance.items.values())):
            if not ch.can_see_item(candidate) or not game_utils.is_name(arg, candidate.name):
                continue
            count += 1
            if count == number:
                return candidate
        return None

    # * True if char can drop obj.
    def can_drop_item(self, item: Items) -> bool:
        """Stock handler.c can_drop_obj: True unless the object is no-drop. An immortal may drop anything."""
        if not item.extra_flags & ExtraFlag.NO_DROP:
            return True
        if not self.is_npc() and self.level >= merc.LEVEL_IMMORTAL:
            return True
        return False

    def get_skill(self, sn: str | int) -> int:
        """One's skill at ``sn`` (-1: by level alone), 0 to 100. A pack may
        answer (hooks.skill_of); stock's is stock_get_skill."""
        return hooks.skill_of(self, sn)

    def stock_get_skill(self, sn: str | int) -> int:
        """Stock handler.c get_skill 380-452."""
        if sn == -1:  # shorthand for level based skills */
            skill = game_utils.c_div(self.level * 5, 2)
        elif sn not in const.skill_table:
            logger.error("BUG: Bad sn %s in get_skill." % sn)
            skill = 0
        elif self.is_pc:
            if (
                self.level < self.guild.level_of(const.skill_table[sn])  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS); None raises AttributeError, as before
                or sn not in cast("Pc", self).learned  # Pc: is_pc above (see Living.is_npc)
            ):
                skill = 0
            else:
                skill = cast("Pc", self).learned[sn]  # Pc: is_pc above (see Living.is_npc)
        else:  # mobiles */
            if const.skill_table[sn].spell_fun is not None:
                skill = 40 + 2 * self.level
            elif sn == "sneak" or sn == "hide":
                skill = self.level * 2 + 20
            elif (sn == "dodge" and cast("Npc", self).off_flags & OffFlag.DODGE) or (  # Npc: the mobiles branch, is_pc is False (see Living.is_npc)
                sn == "parry" and cast("Npc", self).off_flags & OffFlag.PARRY  # Npc: the mobiles branch, is_pc is False (see Living.is_npc)
            ):
                skill = self.level * 2
            elif sn == "shield block":
                skill = 10 + 2 * self.level
            elif sn == "second attack" and (
                self.act & ActFlag.WARRIOR or self.act & ActFlag.THIEF
            ):
                skill = 10 + 3 * self.level
            elif sn == "third attack" and self.act & ActFlag.WARRIOR:
                skill = 4 * self.level - 40
            elif sn == "hand to hand":
                skill = 40 + 2 * self.level
            elif sn == "trip" and cast("Npc", self).off_flags & OffFlag.TRIP:  # Npc: the mobiles branch, is_pc is False (see Living.is_npc)
                skill = 10 + 3 * self.level
            elif sn == "bash" and cast("Npc", self).off_flags & OffFlag.BASH:  # Npc: the mobiles branch, is_pc is False (see Living.is_npc)
                skill = 10 + 3 * self.level
            elif sn == "disarm" and (
                cast("Npc", self).off_flags & OffFlag.DISARM  # Npc: the mobiles branch, is_pc is False (see Living.is_npc)
                or self.act & ActFlag.WARRIOR
                or self.act & ActFlag.THIEF
            ):
                skill = 20 + 3 * self.level
            elif sn == "berserk" and cast("Npc", self).off_flags & OffFlag.BERSERK:  # Npc: the mobiles branch, is_pc is False (see Living.is_npc)
                skill = 3 * self.level
            elif sn == "kick":
                skill = 10 + 3 * self.level
            elif sn == "backstab" and self.act & ActFlag.THIEF:
                skill = 20 + 2 * self.level
            elif sn == "rescue":
                skill = 40 + self.level
            elif sn == "recall":
                skill = 40 + self.level
            elif sn in [
                "sword",
                "dagger",
                "spear",
                "mace",
                "axe",
                "flail",
                "whip",
                "polearm",
            ]:
                skill = 40 + game_utils.c_div(5 * self.level, 2)
            else:
                skill = 0
        if self.daze > 0:
            # Stock handler.c get_skill 443-449 reads skill_table[sn] here
            # even for sn -1 or a bad sn (out of bounds). The port treats
            # those as a skill, not a spell, instead of raising KeyError.
            entry = const.skill_table.get(sn) if isinstance(sn, str) else None
            if entry is not None and entry.spell_fun is not None:
                skill = game_utils.c_div(skill, 2)
            else:
                skill = game_utils.c_div(2 * skill, 3)
        if self.is_pc and cast("Pc", self).condition[merc.COND_DRUNK] > 10:  # Pc: is_pc first (see Living.is_npc)
            skill = game_utils.c_div(9 * skill, 10)

        return max(0, min(skill, 100))

    # for returning weapon information */
    def get_weapon_sn(self) -> str | Literal[-1]:
        """Stock handler.c get_weapon_sn 458-479: no wield (or not a
        weapon) is gsn_hand_to_hand; one of the eight weapon classes gives
        its gsn; anything else, exotic included, is -1. The port keeps
        value[0] as the weapon_table name ("staff" is WEAPON_SPEAR), and
        weapon_table holds each class's gsn. It used to return value[0]
        itself, so check_improve("exotic") or ("staff") raised KeyError."""
        wield = self.get_eq("main_hand")
        if not wield or wield.item_type != merc.ITEM_WEAPON:
            return "hand to hand"
        return hooks.weapon_skill(wield) or -1

    def get_weapon_skill(self, sn: str | int) -> int:
        """Stock handler.c get_weapon_skill 481-505. -1 is exotic: 3 *
        level for a PC as well as an NPC."""
        if self.is_npc():
            if sn == -1:
                skill = 3 * self.level
            elif sn == "hand to hand":
                skill = 40 + 2 * self.level
            else:
                skill = 40 + game_utils.c_div(5 * self.level, 2)
        else:
            if sn == -1:
                skill = 3 * self.level
            else:
                skill = cast("Pc", self).learned.get(sn, 0)  # Pc: is_npc() above (see Living.is_npc)
        return max(0, min(skill, 100))

    # deduct cost from a character */
    def deduct_cost(self, cost: int) -> None:
        """
        :param cost:
        :type cost:
        :return:
        :rtype:
        """
        silver = min(self.silver, cost)
        gold = 0
        if silver < cost:
            gold = game_utils.c_div(cost - silver + 99, 100)
            silver = cost - 100 * gold
        self.gold -= gold
        self.silver -= silver

        if self.gold < 0:
            logger.error("Bug: deduct costs: gold %d < 0" % self.gold)
            self.gold = 0
        if self.silver < 0:
            logger.error("BUG: deduct costs: silver %d < 0" % self.silver)
            self.silver = 0

    # Find a piece of eq on a character.
    def get_eq(self, check_loc: str) -> Items | None:
        """
        :param check_loc:
        :type check_loc:
        :return:
        :rtype:
        """
        if not self:
            return None
        found = False
        if self.equipped.get(check_loc, None):
            found = True
        if not found:
            return None
        else:
            item_id = self.equipped[check_loc]
            # The slot holds an id: found is set only for a truthy one.
            return instance.items[cast(int, item_id)]

    def apply_affect(self, aff_object: Items) -> None:
        """Stock handler.c equip_char 1604-1612: an object that is not
        enchanted gives its index's affects (all but APPLY_SPELL_AFFECT,
        through affect_modify); then each of its own affects goes on, an
        APPLY_SPELL_AFFECT one through affect_to_char. A new object holds
        no copy of its index's affects (db.c create_object), so each
        counts once."""
        for paf in index_affects(aff_object):
            if paf.location != merc.APPLY_SPELL_AFFECT:
                self.affect_modify(paf, True)
        for paf in aff_object.affected:
            if paf.location == merc.APPLY_SPELL_AFFECT:
                self.affect_add(paf)
            else:
                self.affect_modify(paf, True)

    def raw_equip(self, item: Items, to_location: str) -> None:
        """Stock handler.c equip_char: put the object in the slot, apply its armor and affects, add light, and fire the
        wear trigger. A slot already filled is logged and left alone."""
        # Stock handler.c equip_char 1580-1584: a full slot is a bug, and
        # the object is not worn.
        if self.get_eq(to_location) is not None:
            logger.error("BUG: Equip_char: already equipped (%s).", to_location)
            return
        # Stock equip_char sets the one wear_loc: a two-handed weapon holds
        # only the wield slot, never the shield slot as well.
        self.equipped[to_location] = item.instance_id
        item.environment = self.instance_id
        for i in range(4):
            self.armor[i] -= item.apply_ac(i)
        hooks.put_on(self, item, to_location)
        self.apply_affect(item)
        if item.item_type == merc.ITEM_LIGHT and item.value[2] != 0 and self.in_room:
            self.in_room.available_light += 1
        prog_triggers.fire_object("wear", item, self)

    def can_equip(self, item: Items, loc: str) -> bool:
        """True when the object may go in the slot. Below large size, a shield and a two-handed weapon do not go
        together. A player may not wield a weapon over the wield_weight hook's limit. Last, an object of the wrong
        alignment zaps. Each refusal tells the character why."""
        # if item.environment:
        #     logger.debug("item.environment: %s", item.environment)
        #     try:
        #         item.environment.get(item)
        #         logger.debug("item.environment: %s", item.environment)
        #         logger.debug("Successfully ran item.environment.get(item)")
        #     except:
        #         logger.debug("item.environment: %s", item.environment)
        #         logger.exception("Encountered an exception trying to get the item from the environment.")
        #         return

        # Stock wear_obj: below SIZE_LARGE a shield can't go on beside a
        # two-handed weapon. This side has no IS_NPC test. Stock sends this
        # with a plain, unconditional send_to_char - not gated by fReplace,
        # so it speaks on "wear all" too.
        if loc == "off_hand":
            weapon = self.slots.main_hand
            if weapon and weapon.weapon_flags & WeaponFlag.TWO_HANDED and self.size < merc.SIZE_LARGE:
                self.send("Your hands are tied up with your weapon!\n")
                return False
        if not (self.is_npc() or loc != "main_hand"):
            # Also an unconditional send_to_char in stock.
            if item.get_weight() > hooks.wield_weight(self):
                self.send("It is too heavy for you to wield.\n")
                return False
            # Stock wear_obj: a PC below SIZE_LARGE can't wield a two-handed
            # weapon while wearing a shield. Also unconditional in stock.
            if item.weapon_flags & WeaponFlag.TWO_HANDED and self.slots.off_hand and self.size < merc.SIZE_LARGE:
                self.send("You need two hands free for that weapon.\n")
                return False
        # Stock equip_char: the anti-alignment zap is the last check, after
        # every other refusal; a refused wear never zaps.
        if self.zapped_by(item):
            return False
        return True

    def zapped_by(self, item: Items) -> bool:
        """Stock equip_char: an anti-alignment item zaps its wearer, who
        drops it. Returns True when the item was refused this way."""
        if not (
            (item.extra_flags & ExtraFlag.ANTI_EVIL and self.is_evil())
            or (item.extra_flags & ExtraFlag.ANTI_GOOD and self.is_good())
            or (item.extra_flags & ExtraFlag.ANTI_NEUTRAL and self.is_neutral())
        ):
            return False
        handler_game.act(
            "You are zapped by $p and drop it.", self, item, None, merc.TO_CHAR
        )
        handler_game.act(
            "$n is zapped by $p and drops it.", self, item, None, merc.TO_ROOM
        )
        self.get(item)
        self.in_room.put(item)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock equip_char (handler.c 1595, obj_to_room 1775) dereferences the NULL in_room
        return True

    # * Equip a char with an obj.
    @override
    def equip(
        self,
        item: Items,
        replace: bool = False,
        verbose: bool = False,
        verbose_all: bool = False,
        to_loc: str | None = None,
    ) -> None:
        """With `to_loc`, put the item straight into that slot (after the
        can_equip checks): a test and setup helper, not a stock path.

        Without it, this is stock act_obj.c wear_obj(ch, obj, fReplace) with
        fReplace = `replace` (see wear_obj). Stock's messages depend on
        fReplace alone, so `verbose` and `verbose_all` are not read.
        """
        if to_loc:
            if not item.wear_flags & ~(WearFlag.TAKE | WearFlag.NO_SAC) and item.item_type != merc.ITEM_LIGHT:
                return
            if self.can_equip(item, to_loc):
                self.raw_equip(item, to_loc)
            return
        self.wear_obj(item, replace)

    def remove_obj(self, slot: str, fReplace: bool) -> bool:
        """Stock act_obj.c remove_obj (1346-1366): an empty slot is TRUE;
        an occupied one is FALSE unless fReplace, and then unequip_char
        with "You stop using $p." unless the item is NOREMOVE."""
        if self.get_eq(slot) is None:
            return True
        if not fReplace:
            return False
        return self.unequip(slot, True)

    def _equip_char(self, item: Items, slot: str) -> None:
        """Stock handler.c equip_char: a full slot is a bug (1580-1584);
        then the anti-alignment zap; a zapped item is dropped and never
        worn."""
        if self.get_eq(slot) is not None:
            logger.error("BUG: Equip_char: already equipped (%s).", slot)
            return
        if not self.zapped_by(item):
            self.raw_equip(item, slot)

    _PAIR_FULL = {
        "left_finger": ("finger", "You already wear two rings.\n"),
        "neck": ("neck", "You already wear two neck items.\n"),
        "left_wrist": ("wrist", "You already wear two wrist items.\n"),
    }

    def wear_obj(self, item: Items, fReplace: bool) -> None:
        """Stock act_obj.c wear_obj (1375-1668).

        The level gate comes first. Then the item goes by the FIRST wear
        category it has, in stock's order, even when that slot is full: a
        full slot is freed with remove_obj(slot, fReplace), so "wear all"
        (fReplace FALSE) leaves the item alone, silently. The wear message
        is sent before equip_char, so an anti-aligned item's zap follows
        it. A wield's skill line comes after equip_char.
        """
        if not hooks.may_wear(self, item):
            return
        if item.item_type == merc.ITEM_LIGHT:
            category = ("light",)
        else:
            # A pack's places come after stock's (equipment.wear_slot).
            category = next(
                (
                    slots
                    for flag, slots in [
                        *WEAR_SLOTS.items(),
                        *((place.flag, (name,)) for name, place in equipment.PLACES.table.items()),
                    ]
                    if item.wear_flags & flag
                ),
                None,
            )
        if category is None:
            if fReplace:
                self.send("You can't wear, wield, or hold that.\n")
            return
        if len(category) == 2:
            first, second = category
            if (
                self.get_eq(first) is not None
                and self.get_eq(second) is not None
                and not self.remove_obj(first, fReplace)
                and not self.remove_obj(second, fReplace)
            ):
                return
            for slot in category:
                if self.get_eq(slot) is None:
                    self.verbose_wear_strings(item, slot)
                    self._equip_char(item, slot)
                    return
            where, text = self._PAIR_FULL[first]
            logger.error("BUG: Wear_obj: no free %s.", where)
            self.send(text)
            return
        slot = category[0]
        if not self.remove_obj(slot, fReplace):
            return
        if slot == "off_hand":
            weapon = self.get_eq("main_hand")
            if (
                weapon is not None
                and self.size < merc.SIZE_LARGE
                and weapon.weapon_flags & WeaponFlag.TWO_HANDED
            ):
                self.send("Your hands are tied up with your weapon!\n")
                return
        elif slot == "main_hand" and not self.is_npc():
            if item.get_weight() > hooks.wield_weight(self):
                self.send("It is too heavy for you to wield.\n")
                return
            if (
                self.size < merc.SIZE_LARGE
                and item.weapon_flags & WeaponFlag.TWO_HANDED
                and self.get_eq("off_hand") is not None
            ):
                self.send("You need two hands free for that weapon.\n")
                return
        self.verbose_wear_strings(item, slot)
        self._equip_char(item, slot)
        if slot == "main_hand":
            self.weapon_skill_message(item)

    def remove_affect(self, aff_object: Items) -> None:
        """Stock handler.c unequip_char 1644-1688: an object that is not
        enchanted takes its index's affects off (an APPLY_SPELL_AFFECT one
        removes the wearer's matching affect), then its own affects come
        off the same way, with stock's bug lines for an own
        APPLY_SPELL_AFFECT. Each non-spell affect is followed by
        affect_check."""
        for paf in index_affects(aff_object):
            if paf.location == merc.APPLY_SPELL_AFFECT:
                self._remove_spell_affect(paf)
            else:
                self.affect_modify(paf, False)
                self.affect_check(paf.where, paf.bitvector)
        for paf in aff_object.affected:
            if paf.location == merc.APPLY_SPELL_AFFECT:
                logger.error("BUG: Norm-Apply: %d", 0)
                self._remove_spell_affect(paf, log=True)
            else:
                self.affect_modify(paf, False)
                self.affect_check(paf.where, paf.bitvector)

    def _remove_spell_affect(self, paf: handler_game.AFFECT_DATA, log: bool = False) -> None:
        # Stock: the first of the wearer's affects with the same type and
        # level at APPLY_SPELL_AFFECT is removed (`lpaf_next = NULL`).
        for lpaf in self.affected[:]:
            if (
                lpaf.type == paf.type
                and lpaf.level == paf.level
                and lpaf.location == merc.APPLY_SPELL_AFFECT
            ):
                if log:
                    logger.error("BUG: location = %d", lpaf.location)
                    logger.error("BUG: type = %s", lpaf.type)
                self.affect_remove(lpaf)
                break

    # Unequip a char with an obj.
    @override
    def unequip(self, unequip_from: int | str | Items, forced: bool = True, silent: bool = False) -> bool:
        """
        :param unequip_from:
        :type unequip_from:
        :param replace:
        :type replace:
        :return:
        :rtype:
        """
        if isinstance(unequip_from, int):
            try:
                item = instance.items[unequip_from]
            except Exception:
                return False
        elif isinstance(unequip_from, str):
            try:
                item = instance.items[self.equipped[unequip_from]]  # ty: ignore[invalid-argument-type] an empty slot's None raises KeyError, which the except below turns into False, as before
            except Exception:
                return False
        elif hasattr(unequip_from, "is_item") and unequip_from.is_item:
            item = unequip_from
        else:
            return False

        if not item.is_item:
            raise TypeError("Expected item on unequip, got %r" % type(item))
        if not forced:
            return False
        if item.extra_flags & ExtraFlag.NO_REMOVE:
            handler_game.act("You can't remove $p.", self, item, None, merc.TO_CHAR)
            return False
        # AC Removal preceeds the actual clearing of the item from the character equipped dict, and list
        # This is because, apply_ac relies on the item being equipped to figure out its position on the character
        # To determine what to actually apply, or remove.
        self.raw_unequip(item)
        if not silent:
            handler_game.act("$n stops using $p.", self, item, None, merc.TO_ROOM)
            handler_game.act("You stop using $p.", self, item, None, merc.TO_CHAR)
        return True

    def raw_unequip(self, item: Items | None) -> None:
        """Stock handler.c unequip_char: take a worn object off its slot, remove its armor and affects, and dim the
        room's light. Logs a bug if it is not worn."""
        if not item or not item.is_item:
            return None
        # Stock handler.c unequip_char 1634-1638: an object not worn is a
        # bug, and nothing changes.
        if not item.equipped_to:
            logger.error("BUG: Unequip_char: already unequipped.")
            return None
        for i in range(4):
            self.armor[i] += item.apply_ac(i)
        slot = item.equipped_to
        self.equipped[slot] = None
        hooks.taken_off(self, item, slot)
        self.remove_affect(item)
        if (
            item.item_type == merc.ITEM_LIGHT
            and item.value[2] != 0
            and self.in_room
            and self.in_room.available_light > 0
        ):
            self.in_room.available_light -= 1
        prog_triggers.fire_object("remove", item, self)

    def verbose_wear_strings(self, item: Items, slot: str) -> None:
        """
        :param item:
        :type item:
        :param slot:
        :type slot:
        :return:
        :rtype:
        """
        if slot == "light":
            handler_game.act(
                "$n lights $p and holds it.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You light $p and hold it.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "left_finger":
            handler_game.act(
                "$n wears $p on $s left finger.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p on your left finger.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "right_finger":
            handler_game.act(
                "$n wears $p on $s right finger.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p on your right finger.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "neck":
            handler_game.act(
                "$n wears $p around $s neck.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p around your neck.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "collar":
            # Fix round 1, item 4: stock act_obj.c uses the SAME "neck"
            # text for both WEAR_NECK_1 and WEAR_NECK_2 (act_obj.c
            # ~1438-1447), not a distinct "collar" message.
            handler_game.act(
                "$n wears $p around $s neck.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p around your neck.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "body":
            handler_game.act("$n wears $p on $s torso.", self, item, None, merc.TO_ROOM)
            handler_game.act(
                "You wear $p on your torso.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "head":
            handler_game.act("$n wears $p on $s head.", self, item, None, merc.TO_ROOM)
            handler_game.act(
                "You wear $p on your head.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "legs":
            handler_game.act("$n wears $p on $s legs.", self, item, None, merc.TO_ROOM)
            handler_game.act(
                "You wear $p on your legs.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "feet":
            handler_game.act("$n wears $p on $s feet.", self, item, None, merc.TO_ROOM)
            handler_game.act(
                "You wear $p on your feet.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "hands":
            handler_game.act("$n wears $p on $s hands.", self, item, None, merc.TO_ROOM)
            handler_game.act(
                "You wear $p on your hands.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "arms":
            handler_game.act("$n wears $p on $s arms.", self, item, None, merc.TO_ROOM)
            handler_game.act(
                "You wear $p on your arms.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "about_body":
            handler_game.act(
                "$n wears $p about $s torso.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p about your torso.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "waist":
            handler_game.act(
                "$n wears $p about $s waist.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p about your waist.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "left_wrist":
            handler_game.act(
                "$n wears $p around $s left wrist.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p around your left wrist.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "right_wrist":
            handler_game.act(
                "$n wears $p around $s right wrist.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You wear $p around your right wrist.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "off_hand":
            handler_game.act("$n wears $p as a shield.", self, item, None, merc.TO_ROOM)
            handler_game.act("You wear $p as a shield.", self, item, None, merc.TO_CHAR)
            return
        elif slot == "main_hand":
            handler_game.act("$n wields $p.", self, item, None, merc.TO_ROOM)
            handler_game.act("You wield $p.", self, item, None, merc.TO_CHAR)
            return
        elif slot == "held":
            handler_game.act("$n holds $p in $s hand.", self, item, None, merc.TO_ROOM)
            handler_game.act(
                "You hold $p in your hand.", self, item, None, merc.TO_CHAR
            )
            return
        elif slot == "float":
            handler_game.act(
                "$n releases $p to float next to $m.", self, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You release $p and it floats next to you.",
                self,
                item,
                None,
                merc.TO_CHAR,
            )
            return
        elif slot in equipment.PLACES.table:
            place = equipment.PLACES.table[slot]
            if place.to_room:
                handler_game.act(place.to_room, self, item, None, merc.TO_ROOM)
            handler_game.act(place.to_char, self, item, None, merc.TO_CHAR)
            return
        else:
            raise LookupError("Unable to find verbose wear string for %s" % slot)

    def weapon_skill_message(self, item: Items) -> None:
        """Stock act_obj.c wear_obj 1618-1639, after equip_char: the skill
        line for the wielded weapon. A zapped weapon left the hand empty,
        so get_weapon_sn is hand to hand and nothing is said."""
        sn = self.get_weapon_sn()
        if sn == "hand to hand":
            return
        skill = self.get_weapon_skill(sn)
        if skill >= 100:
            handler_game.act(
                "$p feels like a part of you!", self, item, None, merc.TO_CHAR
            )
        elif skill > 85:
            handler_game.act(
                "You feel quite confident with $p.", self, item, None, merc.TO_CHAR
            )
        elif skill > 70:
            handler_game.act(
                "You are skilled with $p.", self, item, None, merc.TO_CHAR
            )
        elif skill > 50:
            handler_game.act(
                "Your skill with $p is adequate.", self, item, None, merc.TO_CHAR
            )
        elif skill > 25:
            handler_game.act(
                "$p feels a little clumsy in your hands.",
                self,
                item,
                None,
                merc.TO_CHAR,
            )
        elif skill > 1:
            handler_game.act(
                "You fumble and almost drop $p.", self, item, None, merc.TO_CHAR
            )
        else:
            handler_game.act(
                "You don't even know which end is up on $p.",
                self,
                item,
                None,
                merc.TO_CHAR,
            )
