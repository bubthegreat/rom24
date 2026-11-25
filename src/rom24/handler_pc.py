from __future__ import annotations

import os
import shutil
import time
import json
import copy
import hashlib
import logging
from typing import TYPE_CHECKING, Any, Self, cast, override

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable

    from rom24.auth import TwoFactorAuth
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.handler_room import Room
    from rom24.notes import Note
    from rom24.world_classes import Gen

logger = logging.getLogger(__name__)

from rom24 import atomic_file
from rom24 import equipment
from rom24 import game_utils
from rom24 import instance
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import merc
from rom24 import const
from rom24 import interp
from rom24 import living
from rom24 import settings
from rom24 import skills
from rom24 import state_checks
from rom24 import update
from rom24 import handler_item
from rom24 import tables
from rom24 import bit
from rom24 import pet_persist
from rom24.miniboa import terminal

# The order the pfile's item lists are saved in. Stock char_to_room and
# obj_to_char/obj_to_obj prepend, so every list is newest-first (Task 2).
# Pfiles written before that appended and carry no marker: their carried
# list and every container's list are oldest-first, and load reverses
# them once (see Pc.__init__). Every save writes the marker.
LIST_ORDER = "newest_first"

# Parity wave 4 Task 3: the one-time pfile repairs applied below in
# Pc.__init__ (_repair_wave4). A pfile without "wave4" in its saved
# "repairs" list has never had them and gets them once, the next time it
# loads; every save writes the marker, same as LIST_ORDER.
REPAIRS = ["wave4"]


def pfile_dir(player_name: str | None) -> str:
    """The folder that holds one character's pfile: login.json (the login
    stub), player.json and inventory/. Stock keeps one file,
    PLAYER_DIR/<Name>.

    Defense in depth: do_delete (src/packs/core/commands/do_delete.py) runs
    shutil.rmtree on this path. Every name reaching here today already
    passed nanny.check_parse_name (isalpha, 2-12 chars), so this cannot be
    reached yet, but raise rather than hand back a path that resolves
    outside PLAYER_DIR, or that uses a path separator to land somewhere
    other than this character's own <initial>/<Name> folder."""
    if not player_name:
        raise ValueError("pfile path escapes PLAYER_DIR: %r" % player_name)
    if os.sep in player_name or (os.altsep and os.altsep in player_name):
        raise ValueError("pfile path escapes PLAYER_DIR: %r" % player_name)
    root = os.path.realpath(settings.PLAYER_DIR)
    path = os.path.realpath(
        os.path.join(settings.PLAYER_DIR, player_name[0].lower(), player_name.capitalize())
    )
    if not path.startswith(root + os.sep):
        raise ValueError("pfile path escapes PLAYER_DIR: %r" % player_name)
    return path


def _room_left_in_the_void(fields: dict[str, Any]) -> None:
    """Stock fwrite_char (save.c 197-201) writes "Room was_in_room->vnum"
    while the character idles in limbo. A pfile the master branch saved
    there holds limbo as its room (_room_vnum 2) and the room it left
    inlined as was_in_room. Read the room left, as stock would have
    written it: its vnum, and no saved id (_read_room looks it up)."""
    was = fields.get("was_in_room")
    if fields.get("_room_vnum") != merc.ROOM_VNUM_LIMBO or not isinstance(was, dict):
        return
    if "vnum" not in was and len(was) == 1:
        was = next(iter(was.values()))  # {"__class__/...Room": {...}}
    vnum = was.get("vnum") if isinstance(was, dict) else None
    if isinstance(vnum, int) and not isinstance(vnum, bool):
        fields["_room_vnum"] = vnum
        fields["_environment"] = None


class Pc(living.Living):
    template_count = 0
    instance_count = 0

    buffer: game_utils.Buffer
    valid: bool
    pwd: str
    auth: TwoFactorAuth | None
    failed_attempts: int
    bamfin: str
    bamfout: str
    _title: str
    last_note: int
    last_idea: int
    last_penalty: int
    last_news: int
    last_changes: int
    perm_hit: int
    perm_mana: int
    perm_move: int
    true_sex: int
    last_level: int
    condition: list[int]  # [DRUNK, FULL, THIRST, HUNGER]
    learned: dict[str, int]
    group_known: dict[str, bool]
    points: int
    confirm_delete: bool
    alias: dict[str, str]
    gen_data: Gen | None
    prompt: str
    prefix: str
    lines: int
    played: int
    logon: int
    practice: int
    train: int
    dampen: bool
    _last_login: float
    _last_logout: float | None
    _saved_room_vnum: int
    _char_list_name: str | None
    _pet_save: dict[str, Any] | None
    _repairs: list[str]
    pnote: Note | None
    _last_saved: float | None
    _md5: str | None

    def __init__(self, template: str | None = None, **kwargs: Any) -> None:  # noqa: ANN401 the pfile codec: from_json passes each saved field, of any JSON type
        from rom24 import handler_item

        super().__init__()
        self.is_pc = True
        self.buffer = game_utils.Buffer()  # the tell replay buffer (recycle.c new_pcdata 408)
        self.valid = False
        self.pwd = ""
        # Stock recycle.c new_char (313-337): ch_zero leaves trust 0 (so
        # get_trust gives the level) and dam_type 0 (attack_table's "hit",
        # until a pfile load sets 17, save.c 639), and the position is
        # POS_STANDING.
        self.trust = 0
        self.dam_type = 0
        self.position = merc.POS_STANDING
        self.auth = None
        self.failed_attempts = 0
        self.bamfin = ""
        self.bamfout = ""
        self._title = ""
        self.last_note = 0
        self.last_idea = 0
        self.last_penalty = 0
        self.last_news = 0
        self.last_changes = 0
        self.perm_hit = 0
        self.perm_mana = 0
        self.perm_move = 0
        self.true_sex = 0
        self.last_level = 0
        self.condition = [0, 48, 48, 48]  # [DRUNK, FULL, THIRST, HUNGER]
        self.learned = {}
        self.group_known = {}
        self.points = 0
        self.confirm_delete = False
        self.alias = {}
        self.gen_data = None
        self.prompt = "<%hhp %mm %vmv> "
        self.prefix = ""
        self.lines = 22
        self.played = 0
        # Stock's clear_char (db.c) stamps logon from the live current_time
        # at character creation; a brand-new Pc (not loaded from a pfile)
        # never goes through Pc.load()'s login stamp below, so it needs the
        # same live value here, not a fixed 0 (which would make current
        # session time look enormous once merc.current_time is advancing).
        self.logon = merc.current_time
        self.practice = 0
        self.train = 0
        self.dampen = False
        self._last_login = time.time()
        self._last_logout = None
        self._saved_room_vnum = merc.ROOM_VNUM_TEMPLE
        # The name instances_by_player is indexed under while this Pc is on
        # the char list (add_to_char_list/remove_from_char_list). A rename
        # after registration must not change which key gets cleaned up.
        self._char_list_name = None
        # The pfile's saved pet block (stock #PET), held until
        # nanny.con_read_motd rebuilds the pet (pet_persist.restore_pet).
        self._pet_save = None
        # The pfile's saved "repairs" marker list (parity wave 4 Task 3),
        # kept as loaded so a save can add this wave's entry without
        # dropping one a later wave already wrote (see the save-time use
        # below and REPAIRS above). to_json skips this; "repairs" is what
        # it writes instead.
        self._repairs = []
        # The note/idea/penalty/news/changes post currently being composed
        # (stock ch->pnote). Never persisted -- stock never saves it either,
        # so it is lost at quit, same as stock.
        self.pnote = None
        if template or kwargs:
            if template and not kwargs:
                self.name = template
                self.instancer()
            if kwargs:
                # Pfiles saved before ch.on held an id inlined the whole
                # furniture object there, and decoding that JSON registered
                # it as a live item. Take the ghost back out before it is
                # copied in; ch.on itself is reset below.
                stale_on = kwargs.pop("on", None)
                if (
                    isinstance(stale_on, handler_item.Items)
                    and instance.items.get(stale_on.instance_id) is stale_on
                ):
                    stale_on.instance_destructor()
                self._pet_save = kwargs.pop("pet_save", None)
                # A pfile saved before reply was left out holds the whole
                # character it pointed at. Stock never saves reply, so a
                # loaded character has none.
                kwargs.pop("reply", None)
                # Nor was_in_room (stock fread_char reads only the room).
                kwargs.pop("was_in_room", None)
                # A pfile with no marker was written oldest-first.
                oldest_first = kwargs.pop("list_order", None) != LIST_ORDER
                # A pfile without "wave4" in its saved repairs has never
                # had the Task 3 one-time fixes (see _repair_wave4 below).
                # The whole list is kept, not just whether "wave4" is in
                # it: a later wave's own marker must survive this load and
                # this save too, even if that wave's code is not running
                # (a rollback, or this one just not having run yet).
                self._repairs = list(kwargs.pop("repairs", None) or [])
                needs_wave4_repairs = "wave4" not in self._repairs
                # Stock fread_char "LogO" (save.c 997): when the pfile was
                # saved. It starts at current_time (733) for a pfile with none.
                lastlogoff = kwargs.pop("logoff", merc.current_time)
                saved_alias = kwargs.pop("alias", {})
                [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]
                self.alias = self._read_aliases(saved_alias)
                # Stock writes a fighting character as standing (save.c
                # 225-226); a pfile saved before that rule may hold either.
                self._fighting = None
                if self.position == merc.POS_FIGHTING:
                    self.position = merc.POS_STANDING
                self._read_room()
                self._read_session_fields()
                # Defensive repair: a pfile saved while affected_by/act/comm
                # was corrupted to None (eg. by the Task 7 rem_bit/set_bit
                # assignment bug) must not keep crashing every load. Replace
                # a None bit field with a fresh, empty one.
                if self.affected_by is None:
                    self.affected_by = bit.Bit(flags=tables.affect_flags)
                if self.act is None:
                    self.act = bit.Bit(
                        merc.PLR_NOSUMMON, [tables.act_flags, tables.plr_flags]
                    )
                # Stock writes Act only when it is not 0 (save.c 214-215), so
                # an act of 0 reads back as load_char_obj's PLR_NOSUMMON (556).
                if not self.act.bits:
                    self.act.set_bit(merc.PLR_NOSUMMON)
                if self.comm is None:
                    self.comm = bit.Bit(
                        merc.COMM_COMBINE | merc.COMM_PROMPT, tables.comm_flags
                    )
                # A half-made pfile from the pre-Task-20 autosave bug saved
                # "_guild": null. Stock fread_char leaves ch->class at
                # new_char's 0, the mage, when the pfile names no class.
                if self.guild is None:
                    self.guild = const.guild_table["mage"]
                self._read_learned()
                # Stock fread_char re-adds every saved group with gn_add.
                self.load_groups(self.group_known)
                # Stock fread_char "Affc" (831-853) puts each affect at the
                # head of ch->affected, so a load reverses the saved list.
                self.affected.reverse()
                self._regain_offline(lastlogoff)
                # Stock never persists master/leader, and saves pets through
                # a separate fwrite_pet block ("pet_save", held above in
                # self._pet_save). The ids we do persist are stale the moment
                # this player logs back in, since whoever/whatever they
                # pointed at did not survive the reboot under the same
                # instance id.
                self.master = None
                self.leader = None
                self.pet = None
                # Stock never saves ch->on either: the furniture's id did
                # not survive the reboot.
                self.on = None
                # A worn item is carried exactly once (stock's single
                # carrying list). Pfiles saved before Task 20 can list a
                # removed item twice; drop the repeats.
                self.inventory = list(dict.fromkeys(self.inventory))
                if oldest_first:
                    self.inventory.reverse()
                # A worn item holds one slot (stock's single wear_loc).
                # Pfiles saved before Wave 2 put a two-handed weapon in
                # off_hand too; main_hand comes first, so it is kept.
                worn = set()
                for slot, item_id in self.equipped.items():
                    if item_id in worn:
                        self.equipped[slot] = None
                    elif item_id:
                        worn.add(item_id)
                # A save cut short before player.json (Pc.save) can leave
                # an object listed here and in a container's newer file.
                # It stays with the first holder that loads it. An id that
                # was live before this pfile began to load is another
                # holder's (another pfile's object, or the world's): it
                # loads as a copy with a fresh id (_load_pfile_object).
                # copies maps each such id to its copy's id.
                live_before = set(instance.items)
                copies = {}
                if self.inventory:
                    for instance_id in self.inventory[:]:
                        if instance_id in copies or (
                            instance_id in instance.items and instance_id not in live_before
                        ):
                            logger.warning(
                                "Pc.__init__: %s's item %d is also in a container; keeping it there.",
                                self.name,
                                instance_id,
                            )
                            self.inventory.remove(instance_id)
                            continue
                        try:
                            obj = self._load_pfile_object(
                                instance_id, oldest_first, live_before, copies
                            )
                            if obj is not None:
                                obj._environment = self.instance_id
                        except ValueError as exc:
                            # The item's save file is gone (hand-deleted, or
                            # a save cut short), or its vnum has no index
                            # (stock save.c fread_obj bugs it and frees the
                            # incomplete object). Drop the id, so the rest
                            # of the pfile still loads and the player can
                            # still log in.
                            logger.warning(
                                "Pc.__init__: %s's item %d did not load (%s); dropping it.",
                                self.name,
                                instance_id,
                                exc,
                            )
                            self.inventory.remove(instance_id)
                            for slot, slot_item_id in list(self.equipped.items()):
                                if slot_item_id == instance_id:
                                    self.equipped[slot] = None
                # Stock wears only what it carries. The old drop/put/sell of
                # a worn item saved a slot whose item had left the inventory;
                # carry it again, so the worn armor and affects the pfile
                # still counts stay matched and extract frees it.
                for item_id in dict.fromkeys(self.equipped.values()):
                    if item_id in copies:
                        # Another holder's object, which this pfile has
                        # already loaded a copy of in a container: the
                        # slot wears the copy.
                        # A key of copies is an object's id.
                        self._follow_copy(cast(int, item_id), copies[item_id])
                        item_id = copies[item_id]
                    if item_id and item_id not in self.inventory:
                        try:
                            obj = self._load_pfile_object(
                                item_id, oldest_first, live_before, copies
                            )
                        except ValueError as exc:
                            logger.warning(
                                "Pc.__init__: %s's equipped item %d did not load (%s); clearing the slot.",
                                self.name,
                                item_id,
                                exc,
                            )
                            for slot, slot_item_id in list(self.equipped.items()):
                                if slot_item_id == item_id:
                                    self.equipped[slot] = None
                            continue
                        if obj is not None:
                            item_id = obj.instance_id
                        self._carry_worn_item(instance.items[item_id])  # ty: ignore[invalid-argument-type] a loaded object has an id (Items.load files it under one); None would raise KeyError, as before
                # A dropped stale id (above) never shrank carry_number /
                # carry_weight, and an orphaned equipped item grew them
                # without a prior total to diff safely against. Recompute
                # both from the inventory that actually loaded, the same
                # per-item rule Living.put/Items.put use (get_number() and
                # get_weight(), which already count a container's contents
                # recursively), instead of trying to patch the saved totals
                # - that way a dropped item's own weight never has to be
                # known to undo it.
                self.carry_number = 0
                self.carry_weight = 0
                for item_id in self.inventory:
                    item = instance.items.get(item_id)
                    if item is not None:
                        self.carry_number += item.get_number()
                        self.carry_weight += item.get_weight()
                self._init_race()
                self._upgrade_version()
                if needs_wave4_repairs:
                    self._repair_wave4()
            # Stock load_char_obj: ch->id = get_pc_id() for every character
            # it makes, new or returning (save.c 554), and fread_char's "Id"
            # key then overwrites it, so a saved character keeps its id but
            # still uses one up. Pfiles saved before the port gave ids hold
            # 0 (or no id): they keep the fresh one, and the next save
            # writes it out.
            fresh_id = game_utils.get_pc_id()
            if not self.id:
                self.id = fresh_id
            # This also puts the Pc on the char list. A Pc made for a login
            # (nanny) is not playing yet: the nanny must take it off with
            # remove_from_char_list() until CON_READ_MOTD puts it back.
            self.instance_setup()
        if self.instance_id:
            Pc.instance_count += 1
        else:
            Pc.template_count += 1
        self._last_saved = None
        self._md5 = None

    @staticmethod
    def _read_aliases(saved: dict[str, str] | list[list[str]]) -> dict[str, str]:
        """Stock fread_char "Alias" (save.c 774-788): the aliases in the
        order they were written, at most MAX_ALIAS (a line past that is
        skipped). A pfile saved before the order was kept holds a dict."""
        pairs = saved.items() if isinstance(saved, dict) else saved
        aliases = {}
        for name, sub in pairs:
            if len(aliases) >= merc.MAX_ALIAS:
                break
            aliases[name] = sub
        return aliases

    def _read_room(self) -> None:
        """Stock fread_char "Room" (save.c 1036-1043) reads a room vnum:
        get_room_index(vnum), or ROOM_VNUM_LIMBO when there is no such room.
        A room's instance id changes at every reboot, so the saved id is
        used only while it is a live room with the saved vnum; otherwise
        the room with that vnum is used, or limbo. A pfile with no saved
        vnum (written by the port before it kept one) keeps the saved id
        while it is still a live room, and otherwise has no room, as stock
        has with no Room line: CON_READ_MOTD then picks the chat room or
        the temple."""
        room = instance.global_instances.get(self._environment)
        if not getattr(room, "is_room", False):
            room = None
        vnum = self._room_vnum
        if vnum is None:
            self._environment = room.instance_id if room is not None else None
            return
        # room is a Room here: anything else became None above.
        if room is None or cast("Room", room).vnum != vnum:
            ids = instance.instances_by_room.get(vnum) or instance.instances_by_room.get(
                merc.ROOM_VNUM_LIMBO
            )
            room = instance.rooms.get(ids[0]) if ids else None
        self._environment = room.instance_id if room is not None else None
        self._room_vnum = cast("Room", room).vnum if room is not None else None

    def _read_session_fields(self) -> None:
        """What stock fwrite_char never writes starts as new_char (recycle.c
        313-337), new_pcdata (400-408) and load_char_obj (save.c 548-569)
        make it: confirm_delete FALSE (560), no prefix, an empty replay
        buffer, no creation data, and timer, wait and daze 0."""
        self.confirm_delete = False
        self.prefix = ""
        self.buffer = game_utils.Buffer()
        self.gen_data = None
        self.timer = 0
        self.wait = 0
        self.daze = 0
        # Stock fread_char "Titl" (1086-1098): fread_string skips leading
        # blanks, then a space goes in front unless the title starts with
        # . , ! or ? (an empty title reads back as one space).
        title = self._title.lstrip() if isinstance(self._title, str) else ""
        self._title = title if title[:1] in (".", ",", "!", "?") else " " + title

    def _read_learned(self) -> None:
        """Stock fread_char "Sk" (save.c 1057-1075): a skill is written only
        when learned > 0 (291-298), and a name skill_lookup cannot find is
        bugged and dropped."""
        learned = {}
        for name, value in self.learned.items():
            if not value or value <= 0:
                continue
            sn = name if name in const.skill_table else handler_magic.skill_lookup(name)
            if sn is None:
                logger.error("BUG: Fread_char: unknown skill. %s", name)
                continue
            learned[sn] = value
        self.learned = learned

    def _regain_offline(self, lastlogoff: int) -> None:
        """Stock fread_char at End (save.c 916-931): hit, mana and move go
        up by (current_time - LogO) * 25 / 7200 percent of what is missing,
        at most 100, unless the character is poisoned or plagued."""
        percent = game_utils.c_div((merc.current_time - lastlogoff) * 25, 2 * 60 * 60)
        percent = min(percent, 100)
        if (
            percent > 0
            and not self.is_affected(merc.AFF_POISON)
            and not self.is_affected(merc.AFF_PLAGUE)
        ):
            self.hit += game_utils.c_div((self.max_hit - self.hit) * percent, 100)
            self.mana += game_utils.c_div((self.max_mana - self.mana) * percent, 100)
            self.move += game_utils.c_div((self.max_move - self.move) * percent, 100)

    def _init_race(self) -> None:
        """Stock load_char_obj's "initialize race" block (save.c 631-653):
        size from pc_race_table, dam_type 17 (punch), the race's skills
        again (group_add, no cost), and the race's aff, imm, res, vuln,
        form and parts. fwrite_char writes no imm, res, vuln, form or
        parts, so those are the race's own bits (new_char zeroes them);
        affected_by is written, so the race's bits are OR'ed in."""
        race = self.race
        pc_race = const.pc_race_table.get(race.name)
        if pc_race is not None:
            self.size = pc_race.size
        self.dam_type = 17
        for skill in pc_race.skills if pc_race is not None else ():
            if not skill:
                break
            self.group_add(skill, False)
        self.affected_by.set_bit(race.aff)
        self.imm_flags = bit.Bit(flags=tables.imm_flags)
        self.imm_flags.set_bit(race.imm)
        self.res_flags = bit.Bit(flags=tables.imm_flags)
        self.res_flags.set_bit(race.res)
        self.vuln_flags = bit.Bit(flags=tables.imm_flags)
        self.vuln_flags.set_bit(race.vuln)
        self.form = bit.Bit(flags=tables.form_flags)
        self.form.set_bit(race.form)
        self.parts = bit.Bit(flags=tables.part_flags)
        self.parts.set_bit(race.parts)

    def _upgrade_version(self) -> None:
        """Stock load_char_obj's version fixups (save.c 656-691). Every
        pfile the port writes says version 5; these run only for an older
        one."""
        if self.version < 2:
            self.group_add("rom basics", False)
            self.group_add(self.guild.base_group, False)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            self.group_add(self.guild.default_group, True)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            self.learned["recall"] = 50
        if self.version < 3 and (self.level > 35 or self._trust > 35):
            self.level = {40: 60, 39: 58, 38: 56, 37: 53}.get(self.level, self.level)
            self._trust = {40: 60, 39: 58, 38: 56, 37: 53, 36: 51}.get(
                self._trust, self._trust
            )
        if self.version < 4:
            self.gold = game_utils.c_div(self.gold, 100)

    def _repair_wave4(self) -> None:
        """Parity wave 4 Task 3, owner ruling 2026-10-12 ("Saved data,
        repaired once on load"): one-time fixes for data a pfile saved
        before a bug fix still carries. Each runs at most once per
        character (see `needs_wave4_repairs` and REPAIRS, both above), and
        each logs once, by name, only when it actually changes something.

        - item 23 (recycle.c new_char): the port's Pc constructor used to
          start every new character at trust 1; stock's new_char leaves 0
          (so get_trust falls through to the level). A saved trust of 1 on
          a character above level 1 is that old bug, not a deliberate
          grant; put it back to 0. A level-1 character keeps its 1 (it may
          be the level the grant was meant for).
        - item 36 (save.c fread_char "Cnd"): the port once built a new
          character's condition as [48, 48, 48, 0] (drunk and hunger
          swapped) instead of stock's [0, 48, 48, 48]. A pfile saved with
          exactly the old order is corrected; any other value loads as
          written, drunk or starving though it may be.
        - wave-3 item 20 (fight.c xp_compute): every pfile saved before
          Task 20 has played 0. Stock's xp_compute cuts xp hard for a low
          played/level ratio (time_per_level maxes out at 12 only once
          played covers 3 hours per level); give such a character credit
          for that much played time, instead of taxing it as brand new.
        - item 35 (save.c fwrite_pet / fread_pet): see
          pet_persist.repair_old_pet.
        """
        if self._trust == 1 and self.level > 1:
            logger.info("Pc.__init__: %s's wave4 repair: trust 1 -> 0.", self.name)
            self._trust = 0
        if self.condition == [48, 48, 48, 0]:
            logger.info(
                "Pc.__init__: %s's wave4 repair: condition order repaired.",
                self.name,
            )
            self.condition = [0, 48, 48, 48]
        if self.played == 0 and self.level > 1:
            self.played = self.level * 3 * 3600
            logger.info(
                "Pc.__init__: %s's wave4 repair: played 0 -> %d.",
                self.name,
                self.played,
            )
        if self._pet_save is not None and pet_persist.repair_old_pet(self._pet_save):
            logger.info(
                "Pc.__init__: %s's wave4 repair: pet armor/act repaired.",
                self.name,
            )

    def _load_pfile_object(
        self, item_id: int, oldest_first: bool, live_before: set[int], copies: dict[int, int]
    ) -> Items | None:
        """Items.load for an object at the top of this pfile (carried or
        worn). Stock fread_obj (save.c 1375) makes a new object for each
        one a pfile holds, so an id another holder had before this pfile
        began to load (in live_before) loads as a copy with a fresh id
        (wave-5 ruling "an object id held by two pfiles becomes two
        objects"). The copy takes the id's place in the carried list and in
        each worn slot, and copies records it. Returns the object, or None
        when Items.load finds the id already live (this pfile loaded it).
        Raises ValueError as Items.load does.

        A live object whose holder id is this character's own instance id
        is this character's: a nanny cleanup (comm._free_unplaced_character,
        stock free_char) that raised partway left it live. It is kept as
        it is, with its contents, and returned; a copy would leave it
        live, pointing at this character, held by no one (wave-6 backlog
        Robustness 3). It leaves the earlier login's Pc
        (_take_from_earlier_login)."""
        live = instance.items.get(item_id)
        if (
            live is not None
            and item_id in live_before
            and item_id not in copies
            # A Pc with no id is no object's holder: None == None would keep
            # an orphan, an object that no holder names.
            and self.instance_id is not None
            and live._environment == self.instance_id
        ):
            logger.warning(
                "Pc.__init__: %s's item %d is still live from an earlier login; keeping it.",
                self.name,
                item_id,
            )
            self._take_from_earlier_login(item_id)
            return live
        fresh = (
            item_id in live_before
            and item_id not in copies
            and item_id in instance.items
        )
        holder = handler_item.holder_name(instance.items[item_id]) if fresh else None
        obj = handler_item.Items.load(
            instance_id=item_id,
            player_name=self.name,
            oldest_first=oldest_first,
            fresh_id=fresh,
            live_before=live_before,
            copies=copies,
        )
        if fresh:
            # Items.load recorded the copy in copies. A fresh load gives the
            # copy back, with its new id: Items.load returns None only for
            # an id already live that it does not copy.
            self._follow_copy(item_id, cast(int, cast("Items", obj).instance_id))
            logger.info(
                "Pc.__init__: %s's item %d is also %s's; loaded as %d.",
                self.name,
                item_id,
                holder,
                cast("Items", obj).instance_id,
            )
        return obj

    def _take_from_earlier_login(self, item_id: int) -> None:
        """A kept object (_load_pfile_object) passes to this Pc. The Pc of
        the earlier login that left it live can still be registered under
        this same instance id, with the object in its inventory: a closed
        descriptor still holds it when its free raised partway. A second
        free of it (close_socket again, from miniboa's on_disconnect) would
        extract the objects this Pc now holds, then take this Pc off the
        char list and out of global_instances, as both Pcs use one id
        (wave-7 backlog Robustness 7). So the object leaves the old Pc's
        inventory, and the old Pc is made inert: it lists nothing and has
        no id, so comm._free_unplaced_character finds nothing to free.
        Stock has no ids: a character who logs in again gets their own
        objects (save.c fread_obj 1375). Stock free_char marks a freed
        character invalid (INVALIDATE, recycle.c 379), so a second
        free_char of it returns at once (349-350); the inert old Pc is the
        port's form of that.

        This runs before instance_setup registers this Pc, so the entry
        under this id is still the earlier login's Pc, if any."""
        old = instance.global_instances.get(self.instance_id)
        if old is self or not isinstance(old, Pc):
            return
        if item_id in old.inventory:
            old.inventory.remove(item_id)
        old.inventory = []
        old.instance_id = None

    def _follow_copy(self, old_id: int, new_id: int) -> None:
        """Put a copy's id in place of the id it was copied from, in the
        carried list and in each worn slot."""
        if old_id in self.inventory:
            self.inventory[self.inventory.index(old_id)] = new_id
        for slot, slot_item_id in list(self.equipped.items()):
            if slot_item_id == old_id:
                self.equipped[slot] = new_id

    def _carry_worn_item(self, item: Items) -> None:
        holder = item.environment  # eg. the room it was dropped in
        if holder is not None and item.instance_id in holder.inventory:  # ty: ignore[missing-union-attribute] an object's holder is a room, a character or a container, never an area
            holder.get(item)
        self.inventory.append(item.instance_id)  # ty: ignore[invalid-argument-type] a live object has an id; only a template has None, and no template is carried
        item.environment = self.instance_id
        # Task 10 carry-in 4: carry_number/carry_weight are recomputed from
        # scratch, from self.inventory, right after every caller of this
        # method returns (see the loop just below __init__'s only call
        # site). Incrementing them here was always overwritten before
        # anything could observe it.

    def __del__(self) -> None:
        try:
            logger.trace("Freeing %s" % str(self))  # ty: ignore[missing-attribute] the standard Logger has no trace, so this raises and the except returns: no __del__ body runs (wave-7 backlog, "Every __del__ stops at its first line")
            if self.instance_id:
                Pc.instance_count -= 1
                # Only this Pc's own entry. An earlier login's Pc with the
                # same id, collected after the character logged in again,
                # must not take the new Pc off the char list (wave-7
                # backlog Robustness 7).
                if instance.players.get(self.instance_id) is self:
                    self.instance_destructor()
            else:
                Pc.template_count -= 1
        except:
            return

    @override
    def __repr__(self) -> str:
        return "<PC: %s ID %d>" % (self.name, self.instance_id)

    def instance_setup(self) -> None:
        """Register the Pc: its id in global_instances, and the char list.
        Stock's load_char_obj leaves a character off char_list until
        CON_READ_MOTD, so the nanny calls remove_from_char_list() on every
        Pc it makes or loads (nanny.con_get_name, nanny._password_accepted)."""
        instance.global_instances[self.instance_id] = self  # ty: ignore[invalid-assignment] a Pc registers with an id (instancer gave one, or its pfile held one); a None id would use the None key, as before
        self.add_to_char_list()

    def add_to_char_list(self) -> None:
        """Stock CON_READ_MOTD: `ch->next = char_list; char_list = ch`.

        instance.characters / players (and the by-name index) are the port's
        char_list: every update loop, autosave and world search walks them.
        """
        instance.characters[self.instance_id] = self  # ty: ignore[invalid-assignment] a Pc registers with an id (instancer gave one, or its pfile held one); a None id would use the None key, as before
        instance.players[self.instance_id] = self  # ty: ignore[invalid-assignment] a Pc registers with an id (instancer gave one, or its pfile held one); a None id would use the None key, as before
        # Remember the name this id is filed under: if something renames
        # this live Pc afterward (self.name changes), remove_from_char_list
        # must still clean up THIS key, not whatever self.name reads then.
        self._char_list_name = self.name
        ids = instance.instances_by_player.setdefault(self.name, [])
        if self.instance_id not in ids:
            ids.append(self.instance_id)  # ty: ignore[invalid-argument-type] a registered Pc has an id (instancer gave one, or its pfile held one); a None id would use the None key, as before

    def remove_from_char_list(self) -> None:
        """Take the character off the port's char_list, where stock's
        load_char_obj leaves a character until CON_READ_MOTD. It stays in
        global_instances, so the objects it carries still resolve to it."""
        if instance.players.pop(self.instance_id, None) is None:
            return  # not on it (still in the nanny)
        del instance.characters[self.instance_id]  # ty: ignore[invalid-argument-type] a registered Pc has an id (instancer gave one, or its pfile held one); a None id would use the None key, as before
        name = self._char_list_name if self._char_list_name is not None else self.name
        ids = instance.instances_by_player.get(name)
        if ids and self.instance_id in ids:
            ids.remove(self.instance_id)
        self._char_list_name = None

    @override
    def instance_destructor(self) -> None:
        self.remove_from_char_list()
        del instance.global_instances[self.instance_id]  # ty: ignore[invalid-argument-type] a registered Pc has an id (instancer gave one, or its pfile held one); a None id would use the None key, as before

    def absorb(self, *args: object) -> None:
        pass

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, title: str) -> None:
        if self.is_npc():
            return
        # Stock act_info.c set_title 2374: title[0] of "" is the NUL, so
        # "" becomes " " (title[:1] is "" here, which is not in the list).
        nospace = [".", ",", "!", "?"]
        if title[:1] in nospace:
            self._title = title
        else:
            self._title = " " + title

    def get_age(self) -> int:
        # Stock merc.h GET_AGE: (int) (17 + (played + current_time - logon) / 72000).
        # merc.current_time is the live game clock (set once per game-loop pass,
        # or by tests); time.time() is the wall clock and must not drive this.
        return 17 + game_utils.c_div(self.played + merc.current_time - self.logon, 72000)

    # command for returning max training score
    def get_max_train(self, stat: int) -> int:
        # Stock handler.c get_max_train 757-758.
        if self.is_npc() or self.level > merc.LEVEL_IMMORTAL:
            return 25
        max = const.pc_race_table[self.race.name].max_stats[stat]
        if self.guild.attr_prime == stat:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            if self.race.name == "human":
                max += 3
            else:
                max += 2
        return min(max, 25)

    # recursively adds a group given its number -- uses group_add */
    def gn_add(self, gn: const.group_type) -> None:
        self.group_known[gn.name] = True
        for i in gn.spells:
            if not i:
                break
            self.group_add(i, False)

    # recursively removes a group given its number -- uses group_remove */
    def gn_remove(self, gn: const.group_type) -> None:
        if gn.name in self.group_known:
            del self.group_known[gn.name]

        for i in gn.spells:
            if not i:
                return
            self.group_remove(i)

    # use for processing a skill or group for addition  */
    def group_add(self, name: str, deduct: bool) -> None:
        if self.is_npc():  # NPCs do not have skills */
            return

        # Stock looks both up by prefix: group "illusion" lists "invis",
        # which is the skill "invisibility".
        sn = handler_magic.skill_lookup(name)
        if sn is not None:
            sn = const.skill_table[sn]
            if self.learned.get(sn.name, 0) == 0:  # i.e. not known (stock == 0)
                self.learned[sn.name] = 1
                if deduct:
                    self.points += sn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            return

        # now check groups */

        gn = skills.group_lookup(name)
        if gn is not None:
            if gn.name not in self.group_known:
                self.group_known[gn.name] = True
                if deduct:
                    self.points += gn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before

            self.gn_add(gn)  # make sure all skills in the group are known */

    # used for processing a skill or group for deletion -- no points back! */
    def group_remove(self, name: str) -> None:
        # Stock returns once skill_lookup finds the skill, learned or not:
        # "heal" must never fall through to the prefix group "healing".
        sn = handler_magic.skill_lookup(name)
        if sn is not None:
            self.learned.pop(sn, None)
            return

        # now check groups */
        gn = skills.group_lookup(name)
        if gn is not None and gn.name in self.group_known:
            del self.group_known[gn.name]
            self.gn_remove(gn)  # be sure to call gn_add on all remaining groups */

    def load_groups(self, saved: Iterable[str]) -> None:
        """Stock fread_char calls gn_add for each saved group ("Gr"), so a
        skill added to a group later reaches existing characters. A name
        group_lookup cannot find is dropped (stock bugs it)."""
        self.group_known = {}
        for name in saved:
            gn = skills.group_lookup(name)
            if gn is None:
                logger.error("BUG: Fread_char: unknown group %r for %s.", name, self.name)
            else:
                self.gn_add(gn)

    def _gen_data(self, caller: str) -> "Gen":
        """The creation choices (gen_data). Raises AttributeError, naming
        caller, when there are none.

        nanny sets gen_data from CON_DEFAULT_CHOICE to "done" (nanny.py
        540-609), the only time the creation menus run. Reading None raised
        AttributeError, so a missing gen_data still does, with this name."""
        gen = self.gen_data
        if gen is None:
            raise AttributeError("%s: no gen_data" % caller)
        return gen

    # shows skills, groups and costs (only if not bought) */
    def list_group_costs(self) -> None:
        if self.is_npc():
            return
        col = 0
        self.send(
            "%-18s %-5s %-18s %-5s %-18s %-5s\n"
            % ("group", "cp", "group", "cp", "group", "cp")
        )

        gen = self._gen_data("list_group_costs")
        for gn, group in const.group_table.items():
            if (
                gn not in gen.group_chosen
                and gn not in self.group_known
                and group.rating[self.guild.name] > 0  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            ):
                self.send(
                    "%-18s %-5d "
                    % (const.group_table[gn].name, group.rating[self.guild.name])  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                )
                col += 1
                if col % 3 == 0:
                    self.send("\n")
        if col % 3 != 0:
            self.send("\n")
        self.send("\n")
        col = 0

        self.send(
            "%-18s %-5s %-18s %-5s %-18s %-5s\n"
            % ("skill", "cp", "skill", "cp", "skill", "cp")
        )

        for sn, skill in const.skill_table.items():
            if (
                sn not in gen.skill_chosen
                and self.learned.get(sn, 0) == 0  # stock learned[sn] == 0
                and skill.spell_fun is None
                and skill.rating[self.guild.name] > 0  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            ):
                self.send("%-18s %-5d " % (skill.name, skill.rating[self.guild.name]))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                col += 1
                if col % 3 == 0:
                    self.send("\n")
        if col % 3 != 0:
            self.send("\n")
        self.send("\n")

        self.send("Creation points: %d\n" % self.points)
        self.send(
            "Experience per level: %d\n"
            % self.exp_per_level(gen.points_chosen)
        )
        return

    def list_group_chosen(self) -> None:
        if self.is_npc():
            return
        col = 0
        self.send(
            "%-18s %-5s %-18s %-5s %-18s %-5s"
            # Stock "cp\n\r" is four characters, so "%-5s" adds one space.
            % ("group", "cp", "group", "cp", "group", "cp\n\r")
        )

        gen = self._gen_data("list_group_chosen")
        for gn, group in const.group_table.items():
            if gn in gen.group_chosen and group.rating[self.guild.name] > 0:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.send("%-18s %-5d " % (group.name, group.rating[self.guild.name]))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                col += 1
                if col % 3 == 0:
                    self.send("\n")
        if col % 3 != 0:
            self.send("\n")
        self.send("\n")

        col = 0

        self.send(
            "%-18s %-5s %-18s %-5s %-18s %-5s"
            % ("skill", "cp", "skill", "cp", "skill", "cp\n\r")
        )

        for sn, skill in const.skill_table.items():
            if sn in gen.skill_chosen and skill.rating[self.guild.name] > 0:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.send("%-18s %-5d " % (skill.name, skill.rating[self.guild.name]))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                col += 1
                if col % 3 == 0:
                    self.send("\n")
        if col % 3 != 0:
            self.send("\n")
        self.send("\n")

        self.send("Creation points: %d\n" % gen.points_chosen)
        self.send(
            "Experience per level: %d\n"
            % self.exp_per_level(gen.points_chosen)
        )
        return

    # this procedure handles the input parsing for the skill generator */
    def parse_gen_groups(self, argument: str) -> bool:
        from rom24.game_utils import read_word

        if not argument.strip():
            return False

        argument, arg = read_word(argument)
        if "help".startswith(arg):
            if not argument:
                self.do_help("group help")
                return True

            self.do_help(argument)
            return True

        if "add".startswith(arg):
            if not argument:
                self.send("You must provide a skill name.\n")
                return True

            # Stock reads ch->gen_data only once a lookup found the name
            # (skills.c 691-694, 725-728).
            gn = skills.group_lookup(argument)
            if gn is not None:
                gen = self._gen_data("parse_gen_groups add")
                if gn.name in gen.group_chosen or gn.name in self.group_known:
                    self.send("You already know that group!\n")
                    return True

                if gn.rating[self.guild.name] < 1:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("That group is not available.\n")
                    return True

                # Close security hole */
                if gen.points_chosen + gn.rating[self.guild.name] > 300:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("You cannot take more than 300 creation points.\n")
                    return True

                self.send("%s group added\n" % gn.name)
                gen.group_chosen[gn.name] = True
                gen.points_chosen += gn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.gn_add(gn)
                self.points += gn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                return True

            sn = handler_magic.skill_lookup(argument)
            if sn is not None:
                gen = self._gen_data("parse_gen_groups add")
                sn = const.skill_table[sn]
                if sn.name in gen.skill_chosen or self.learned.get(sn.name, 0) > 0:
                    self.send("You already know that skill!\n")
                    return True

                if sn.rating[self.guild.name] < 1 or sn.spell_fun is not None:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("That skill is not available.\n")
                    return True
                # Close security hole */
                if gen.points_chosen + sn.rating[self.guild.name] > 300:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("You cannot take more than 300 creation points.\n")
                    return True

                self.send("%s skill added\n" % sn.name)
                gen.skill_chosen[sn.name] = True
                gen.points_chosen += sn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.learned[sn.name] = 1
                self.points += sn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                return True

            self.send("No skills or groups by that name...\n")
            return True

        if arg == "drop":  # stock: !strcmp(arg, "drop"), the whole word only
            if not argument:
                self.send("You must provide a skill to drop.\n")
                return True

            # Stock reads ch->gen_data only once a lookup found the name
            # (skills.c 771-772, 787-788).
            gn = skills.group_lookup(argument)
            if gn is not None:
                gen = self._gen_data("parse_gen_groups drop")
                if gn.name in gen.group_chosen:
                    self.send("Group dropped.\n")
                    del gen.group_chosen[gn.name]
                    gen.points_chosen -= gn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.gn_remove(gn)
                    # Stock then loops over every group re-adding
                    # group_chosen[gn] -- the group it has just cleared -- so it
                    # re-adds nothing: a skill another chosen group also teaches
                    # stays removed.
                    self.points -= gn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    return True

            sn = handler_magic.skill_lookup(argument)
            if sn is not None:
                gen = self._gen_data("parse_gen_groups drop")
                if sn in gen.skill_chosen:
                    sn = const.skill_table[sn]
                    self.send("Skill dropped.\n")
                    del gen.skill_chosen[sn.name]
                    gen.points_chosen -= sn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.learned.pop(sn.name, None)
                    self.points -= sn.rating[self.guild.name]  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    return True

            self.send("You haven't bought any such skill or group.\n")
            return True

        if "premise".startswith(arg):
            self.do_help("premise")
            return True

        if "list".startswith(arg):
            self.list_group_costs()
            return True

        if "learned".startswith(arg):
            self.list_group_chosen()
            return True

        if "info".startswith(arg):
            self.do_groups(argument)
            return True

        return False

    # shows all groups, or the sub-members of a group */
    # checks for skill improvement */
    def check_improve(self, sn: str | const.skill_type, success: bool, multiplier: int) -> None:
        if self.is_npc():
            return
        if type(sn) == str:
            sn = const.skill_table[sn]

        if (
            self.level < sn.skill_level[self.guild.name]  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses. A Pc also has a guild once creation chose one (nanny CON_GET_NEW_CLASS); None raises AttributeError, as before
            or sn.rating[self.guild.name] == 0  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses. A Pc also has a guild once creation chose one (nanny CON_GET_NEW_CLASS); None raises AttributeError, as before
            or self.learned.get(sn.name, 0) == 0  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
            or self.learned[sn.name] == 100  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
        ):
            return  # skill is not known */

        # check to see if the character has a chance to learn */
        chance = 10 * const.int_app[self.stat(merc.STAT_INT)].learn
        chance = game_utils.c_div(chance, multiplier * sn.rating[self.guild.name] * 4)  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses. A Pc also has a guild once creation chose one (nanny CON_GET_NEW_CLASS); None raises AttributeError, as before
        chance += self.level

        if game_utils.number_range(1, 1000) > chance:
            return

        # now that the character has a CHANCE to learn, see if they really have */

        if success:
            chance = max(5, min(100 - self.learned[sn.name], 95))  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
            if game_utils.number_percent() < chance:
                self.send("You have become better at %s!\n" % sn.name)  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
                self.learned[sn.name] += 1  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
                update.gain_exp(self, 2 * sn.rating[self.guild.name])  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses. A Pc also has a guild once creation chose one (nanny CON_GET_NEW_CLASS); None raises AttributeError, as before
        else:
            chance = max(5, min(game_utils.c_div(self.learned[sn.name], 2), 30))  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
            if game_utils.number_percent() < chance:
                self.send(
                    "You learn from your mistakes, and your %s skill improves.\n"
                    % sn.name  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
                )
                self.learned[sn.name] += game_utils.number_range(1, 3)  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
                self.learned[sn.name] = min(self.learned[sn.name], 100)  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses
                update.gain_exp(self, 2 * sn.rating[self.guild.name])  # ty: ignore[missing-union-attribute] sn is a skill_table entry here: a name became one above (type(sn) == str), and ty keeps str subclasses. A Pc also has a guild once creation chose one (nanny CON_GET_NEW_CLASS); None raises AttributeError, as before

    # Npc.interpret runs Pc.interpret, which calls this, for a mob too.
    def check_social(ch: Living, command: str, argument: str) -> bool:
        # Stock interp.c check_social (536-543): the FIRST social, in table
        # order, whose name starts with the command (str_prefix). The port
        # kept the last one ("sm" was smirk, not smile).
        cmd = None
        for social in merc.social_list:
            if social.name.lower().startswith(command):
                cmd = social
                break
        if not cmd:
            return False
        if not ch.is_npc() and ch.comm.is_set(merc.COMM_NOEMOTE):
            ch.send("You are anti-social!\n")
            return True

        if ch.position == merc.POS_DEAD:
            ch.send("Lie still; you are DEAD.\n")
            return True
        if ch.position == merc.POS_INCAP or ch.position == merc.POS_MORTAL:
            ch.send("You are hurt far too bad for that.\n")
            return True
        if ch.position == merc.POS_STUNNED:
            ch.send("You are too stunned to do that.\n")
            return True
        if ch.position == merc.POS_SLEEPING:
            # I just know this is the path to a 12" 'if' statement.  :(
            # But two players asked for it already!  -- Furey
            if cmd.name != "snore":
                ch.send("In your dreams, or what?\n")
                return True
        holder, arg = game_utils.read_word(argument)
        victim = ch.get_char_room(arg)
        if not arg:
            handler_game.act(cmd.others_no_arg, ch, None, victim, merc.TO_ROOM)
            handler_game.act(cmd.char_no_arg, ch, None, victim, merc.TO_CHAR)
        elif not victim:
            ch.send("They aren't here.\n")
        elif victim == ch:
            handler_game.act(cmd.others_auto, ch, None, victim, merc.TO_ROOM)
            handler_game.act(cmd.char_auto, ch, None, victim, merc.TO_CHAR)
        else:
            handler_game.act(cmd.others_found, ch, None, victim, merc.TO_NOTVICT)
            handler_game.act(cmd.char_found, ch, None, victim, merc.TO_CHAR)
            handler_game.act(cmd.vict_found, ch, None, victim, merc.TO_VICT)

            if (
                not ch.is_npc()
                and victim.is_npc()
                and not victim.is_affected(merc.AFF_CHARM)
                and state_checks.IS_AWAKE(victim)
                and victim.desc is None
            ):
                # Stock switches on number_bits(4) (0..15): cases 0-8 echo
                # the found message, 9-12 slap, and 13-15 fall through to no
                # default (do nothing). randint(0, 12) dropped the 13-15
                # no-op outcomes, making this always do something.
                num = game_utils.number_bits(4)
                if num in [0, 1, 2, 3, 4, 5, 6, 7, 8]:
                    handler_game.act(
                        cmd.others_found, victim, None, ch, merc.TO_NOTVICT
                    )
                    handler_game.act(cmd.char_found, victim, None, ch, merc.TO_CHAR)
                    handler_game.act(cmd.vict_found, victim, None, ch, merc.TO_VICT)

                elif num in [9, 10, 11, 12]:
                    handler_game.act("$n slaps $N.", victim, None, ch, merc.TO_NOTVICT)
                    handler_game.act("You slap $N.", victim, None, ch, merc.TO_CHAR)
                    handler_game.act("$n slaps you.", victim, None, ch, merc.TO_VICT)
        return True

    # Npc.interpret runs this for a mob too (stock interpret is one function).
    @override
    def interpret(self: Living, argument: str) -> None:
        # Strip leading spaces.
        argument = argument.lstrip()

        if not argument:
            return

        # No hiding.
        self.affected_by.rem_bit(merc.AFF_HIDE)

        # Implement freeze command.
        if not self.is_npc() and self.act.is_set(merc.PLR_FREEZE):
            self.send("You're totally frozen!\n")
            return
        # Grab the command word.
        # Special parsing so ' can be a command,
        #   also no spaces needed after punctuation.
        logline = argument
        if not argument[0].isalpha() and not argument[0].isdigit():
            command = argument[0]
            argument = argument[1:].lstrip()
        else:
            argument, command = game_utils.read_word(argument)
        # Look for command in command table.
        trust = self.trust
        cmd = interp.find_command(command, trust)

        # * Log and snoop. Stock interp.c 434-452: a word that is no command
        # stops on the table's end row, which is LOG_NORMAL; a LOG_NEVER
        # command (password) blanks the logline, so the log line and the
        # snooper get an empty line, never the text.
        log = cmd.log if cmd else merc.LOG_NORMAL
        if log == merc.LOG_NEVER:
            logline = ""
        # The port's debug trace of every line, with the same blank logline
        # (it printed a password line whole).
        logger.debug("Char %s ran %s", self.name, logline)
        if (
            (not self.is_npc() and self.act.is_set(merc.PLR_LOG))
            or settings.LOGALL
            or log == merc.LOG_ALWAYS
        ):
            # Stock interp.c 442-444: the line is wiznet's act format (its
            # "$" codes still work there, and its brackets print as typed)
            # and the log line, which has no colour pass and keeps it raw.
            # A mob's name (a switched immortal's body) is what `string`
            # set, so it goes in as typed too.
            log_buf = "Log %s: %s" % (self.name, logline)
            handler_game.wiznet(
                "Log %s: %s" % (terminal.as_typed(self.name), terminal.as_typed(logline)),
                self,
                None,
                merc.WIZ_SECURE,
                0,
                self.trust,
            )
            logger.info(log_buf)
        if self.desc and self.desc.snoop_by:
            # Stock interp.c 449-451: the snooper gets the line as typed.
            self.desc.snoop_by.send("% ")
            self.desc.snoop_by.send(terminal.as_typed(logline))
            self.desc.snoop_by.send("\n")
        if not cmd:
            # * Look for command in socials table.
            if not Pc.check_social(self, command, argument):
                # DETAILED_INVALID_COMMANDS is a port toggle (an owner
                # decision, wave-4 backlog) for players only; stock's text
                # is "Huh?\n" (interp.c 460), and this text ends "\n" too.
                if settings.DETAILED_INVALID_COMMANDS and not self.is_npc():
                    # TODO: Levenshtein distance over cmd_table, also add a wait_state to prevent horrors
                    self.send("Huh? '%s' is not a valid command.\n" % terminal.as_typed(command))
                else:
                    self.send("Huh?\n")
            return
        # * Pc not in position for command?
        if self.position < cmd.position:
            if self.position == merc.POS_DEAD:
                self.send("Lie still; you are DEAD.\n")
            elif self.position == merc.POS_MORTAL or self.position == merc.POS_INCAP:
                self.send("You are hurt far too bad for that.\n")
            elif self.position == merc.POS_STUNNED:
                self.send("You are too stunned to do that.\n")
            elif self.position == merc.POS_SLEEPING:
                self.send("In your dreams, or what?\n")
            elif self.position == merc.POS_RESTING:
                self.send("Nah... You feel too relaxed...\n")
            elif self.position == merc.POS_SITTING:
                self.send("Better stand up first.\n")
            elif self.position == merc.POS_FIGHTING:
                self.send("No way!  You are still fighting!\n")
            return

        # Dispatch the command.
        if cmd.default_arg:
            cmd.do_fun(self, cmd.default_arg)
            return
        cmd.do_fun(self, argument.lstrip())

    # Serialization
    def _pfile_objects(self) -> list[Items]:
        """The objects at the top of this character's pfile: each carried
        object stock fwrite_obj writes (save.c 145-147, 420-423), and a worn
        one a pre-Task-20 pfile left out of the inventory."""
        top = []
        worn_only = [i for i in self.equipped.values() if i and i not in self.inventory]
        for item_id in list(self.inventory) + worn_only:
            item = instance.items.get(item_id)
            if item is not None and item not in top and handler_item.pfile_keeps(self, item):
                top.append(item)
        return top

    def _pfile_object_ids(self) -> set[int | None]:
        """The id of every object this character's pfile holds, nested
        ones too."""
        ids = set()
        stack = self._pfile_objects()
        while stack:
            item = stack.pop()
            if item.instance_id in ids:
                continue
            ids.add(item.instance_id)
            for child_id in item.inventory:
                child = instance.items.get(child_id)
                if child is not None and handler_item.pfile_keeps(self, child):
                    stack.append(child)
        return ids

    @override
    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 9).
            outer_encoder = instance.to_json

        tmp_dict = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
            elif str(k) in ("desc", "send"):
                continue
            elif str(k) in (
                "_last_saved",
                "_md5",
                "_pet_save",
                "_repairs",
                "pnote",
                "_char_list_name",
                # Stock save.c fwrite_char never writes ch->reply: it is a
                # pointer to a live character. Writing it inlined that whole
                # character into the pfile, and two players who had traded
                # tells recursed until RecursionError.
                "reply",
                # Nor ch->was_in_room (a live room); see "Room" below.
                "was_in_room",
                # Nor pcdata->buffer, the tell replay buffer; a load starts
                # it empty (_read_session_fields).
                "buffer",
            ):
                continue
            else:
                tmp_dict[k] = v

        # Stock save.c fwrite_char (197-201) writes "Room": was_in_room's
        # vnum while the character idles in limbo, else its own room. The
        # port's room is _environment (the room's id) and _room_vnum.
        if (
            self.was_in_room is not None
            and self.in_room is not None
            and self.in_room.vnum == merc.ROOM_VNUM_LIMBO
        ):
            tmp_dict["_environment"] = self.was_in_room.instance_id
            tmp_dict["_room_vnum"] = self.was_in_room.vnum
        elif self.in_room is None:
            # In no room at all, stock writes Room 3001 (save.c 201).
            tmp_dict["_environment"] = None
            tmp_dict["_room_vnum"] = merc.ROOM_VNUM_TEMPLE

        # The rest of stock fwrite_char's rules (save.c 164-327):
        # LogO is the time of this save (173); fread_char's End reads it
        # back to give back hit, mana and move for the time away.
        tmp_dict["logoff"] = merc.current_time
        # Vers is always 5 (174); ch->version itself is not changed.
        tmp_dict["version"] = 5
        # Gold and Silv are 0 unless positive (205-212).
        tmp_dict["gold"] = self.gold if self.gold > 0 else 0
        tmp_dict["silver"] = self.silver if self.silver > 0 else 0
        # A fighting character is saved standing (225-226).
        if self.position == merc.POS_FIGHTING:
            tmp_dict["position"] = merc.POS_STANDING
        # The aliases, in order (281-289). A JSON object would come back
        # sorted (sort_keys), so they are saved as [name, substitution].
        tmp_dict["alias"] = [[name, sub] for name, sub in self.alias.items()]
        # A skill only when it is learned (291-298).
        tmp_dict["learned"] = {sn: v for sn, v in self.learned.items() if v > 0}
        # An affect only when its type is a skill (309-312).
        tmp_dict["affected"] = [
            paf for paf in self.affected if handler_item.saved_affect(paf)
        ]
        # The objects fwrite_obj writes (420-423); a worn object that is
        # not written leaves its slot empty.
        kept = self._pfile_object_ids()
        tmp_dict["inventory"] = [item_id for item_id in self.inventory if item_id in kept]
        tmp_dict["slots"] = equipment.Equipped(
            {
                slot: (item_id if item_id in kept else None)
                for slot, item_id in self.equipped.items()
            }
        )

        # Stock writes Plyd as ch->played + (current_time - ch->logon) on
        # every save (save.c fwrite_char), without ever mutating ch->played
        # itself mid-session - the next load's base is always "played at
        # last save/load", and the clock accrues again from the fresh
        # logon stamped by Pc.load(). Mirror that here: compute the live
        # total for the saved file, but leave self.played untouched so a
        # second save in the same session doesn't double-count.
        tmp_dict["played"] = self.played + int(merc.current_time - self.logon)

        # Stock save_char_obj writes the #PET block in the same file. A pet
        # not yet rebuilt (a save between the pfile load and the MOTD) keeps
        # its loaded block: stock has already built that pet by then.
        pet_save = pet_persist.pet_block(self)
        if pet_save is None:
            pet_save = self._pet_save
        if pet_save is not None:
            tmp_dict["pet_save"] = pet_save
        # Every list this save writes is newest-first (see LIST_ORDER).
        tmp_dict["list_order"] = LIST_ORDER
        # Every wave4 one-time repair has already run (see REPAIRS,
        # _repair_wave4): a pfile this save writes never needs them again.
        # Keep whatever marker this pfile already had (self._repairs, as
        # loaded) and add only the entries it is missing from REPAIRS, so
        # an unknown or future marker this code does not know about is
        # never dropped. Never write the shared REPAIRS list itself: two
        # characters saving in the same process must not share one list.
        tmp_dict["repairs"] = self._repairs + [
            entry for entry in REPAIRS if entry not in self._repairs
        ]

        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {cls_name: outer_encoder(tmp_dict)}

    @classmethod
    @override
    def from_json(
        cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 9).
            outer_decoder = instance.from_json

        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            tmp_data = outer_decoder(data[cls_name])
            return cls(**tmp_data)
        return data

    def save_stub(self, logout: bool = False) -> None:
        if logout:
            self._last_logout = time.time()
        pathname = pfile_dir(self.name)
        os.makedirs(pathname, 0o755, True)
        filename = os.path.join(pathname, "login.json")
        stub = dict({})
        stub["name"] = self.name
        stub["pwd"] = self.pwd
        stub["auth"] = self.auth
        stub["is_immortal"] = self.is_immortal()
        stub["is_banned"] = self.act.is_set(merc.PLR_DENY)
        # PLR_PERMIT (BAN_PERMIT's exemption) must be readable before the
        # full pfile loads, at con_get_name's password-gate point -- so it
        # goes in the save_stub, not the player.json-only path.
        stub["is_permit"] = bool(self.act.is_set(merc.PLR_PERMIT))
        stub["instance_id"] = self.instance_id
        stub["last_login"] = self._last_login
        stub["last_logout"] = self._last_logout
        stub["room"] = self._saved_room_vnum
        js = json.dumps(stub, default=instance.to_json, indent=4, sort_keys=True)
        atomic_file.write_text(filename, js)

    @classmethod
    def load_stub(cls, player_name: str | None = None) -> dict[str, Any] | None:
        if not player_name:
            raise KeyError("Player name is required to load a player!")

        pathname = pfile_dir(player_name)
        filename = os.path.join(pathname, "login.json")

        if os.path.isfile(filename):
            logger.info("Loading %s player stub data", player_name)
            with open(filename, "r") as fp:
                data = json.load(fp, object_hook=instance.from_json)
            if isinstance(data, dict):
                return data
            else:
                logger.error("Could not load player stub file for %s", player_name)
                return None
        else:
            logger.error("Could not open player stub file for %s", player_name)
            return None

    def save(self, logout: bool = False, force: bool = False) -> None:
        """Stock save.c save_char_obj (106-157) writes the whole character
        on every call. The port skipped a save within SAVE_LIMITER (300 s)
        of the last one unless it was forced, so a caller that did not
        force it (do_password, do_steal, the authenticator, the first
        player's promotion) could lose its change. `force` no longer
        matters here; it stays for the callers."""
        self._last_saved = time.time()
        pathname = pfile_dir(self.name)
        os.makedirs(pathname, 0o755, True)
        filename = os.path.join(pathname, "player.json")
        # logger.info('Saving %s', filename)
        js = json.dumps(self, default=instance.to_json, indent=4, sort_keys=True)

        # Stock writes the whole pfile to TEMP_FILE and renames it over the
        # old one (save.c 136-155), so a save cut short leaves the last
        # whole pfile. The port's pfile is several files: player.json lists
        # the carried objects, and each object's file lists what it holds.
        # Write the object files first (stock fwrite_obj, 145-147), then
        # player.json, the commit point, then the login stub, which is read
        # from player.json's values. A save cut short before player.json
        # leaves the old one, whose objects' files all still exist: an
        # object moved since may be listed twice, but none is lost. Only
        # then are the files of objects no longer carried removed.
        for item in self._pfile_objects():
            item.save(
                in_inventory=True,
                player_name=self.name,
                force=True,
                keep=lambda obj: handler_item.pfile_keeps(self, obj),
            )
        atomic_file.write_text(filename, js)
        self._md5 = hashlib.md5(js.encode("utf-8")).hexdigest()
        self.save_stub(logout)

        # Stock rewrites the one pfile, so it holds only what this save
        # wrote. Remove the file of every object it did not write (one the
        # character dropped, sold or gave away since the last save).
        kept = self._pfile_object_ids()
        inventory_dir = os.path.join(pathname, "inventory")
        if os.path.isdir(inventory_dir):
            for fname in os.listdir(inventory_dir):
                stem = fname[: -len("-item.json")]
                if fname.endswith("-item.json") and stem.isdigit() and int(stem) not in kept:
                    try:
                        os.remove(os.path.join(inventory_dir, fname))
                    except FileNotFoundError:
                        pass
        # Every carried item now lives in inventory/. An equipment/ folder
        # only holds stale copies from the old drop/put/sell of a worn item
        # (it lay in a room); left in place, a copy could load the item into
        # that room as well as onto the player.
        equipment_dir = os.path.join(pathname, "equipment")
        if os.path.isdir(equipment_dir):
            shutil.rmtree(equipment_dir, ignore_errors=True)

    @classmethod
    def load(cls, player_name: str | None = None) -> Pc | None:
        if not player_name:
            raise KeyError("Player name is required to load a player!")

        pathname = pfile_dir(player_name)
        filename = os.path.join(pathname, "player.json")

        if os.path.isfile(filename):
            logger.info("Loading %s player data", player_name)
            with open(filename, "r") as fp:
                raw = json.load(fp)
            # A pfile saved before to_json left reply and was_in_room out
            # holds the whole character or room they pointed at. Decoding
            # that would build (and register over the live one) a copy of
            # it, so drop them first. Stock never saves either pointer.
            for fields in raw.values() if isinstance(raw, dict) else ():
                if isinstance(fields, dict):
                    _room_left_in_the_void(fields)
                    fields.pop("reply", None)
                    fields.pop("was_in_room", None)
            obj = json.loads(json.dumps(raw), object_hook=instance.from_json)
            if isinstance(obj, Pc):
                obj._last_login = time.time()
                obj._last_logout = None
                # Stock sets ch->logon = current_time where a connection
                # starts playing a character (db.c clear_char / recycle.c);
                # this port's equivalent moment is loading the pfile back
                # in at login. The pfile's own "logon" value (whatever it
                # was when last saved) must not survive into this session,
                # or played-time math below would count the gap between
                # sessions as played time.
                obj.logon = merc.current_time
                # Pc.__init__(**kwargs), called by from_json just above to
                # build obj, already loaded every inventory and worn item
                # once; loading them again here only duplicated the work and
                # logged a spurious "already loaded" warning per item.
                return obj
            else:
                logger.error("Could not load player file for %s", player_name)
                return None
        else:
            logger.error("Could not open player file for %s", player_name)
            return None
