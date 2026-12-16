"""A player character: its saved fields, skills and groups, titles, the skill generator and social handling."""

from __future__ import annotations

import logging
import os
import shutil
import time
from typing import TYPE_CHECKING, Any, cast, override

if TYPE_CHECKING:
    from collections.abc import Iterable

    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.notes import Note
    from rom24.world_classes import Gen


from rom24 import (
    const,
    equipment,
    game_utils,
    handler_game,
    handler_item,
    handler_magic,
    hooks,
    instance,
    interp,
    living,
    merc,
    pet_persist,
    player_files,
    sections,
    settings,
    skills,
    state_checks,
    update,
)
from rom24.auth import TwoFactorAuth
from rom24.flags import AffectFlag, CommFlag, FormFlag, ImmFlag, PartFlag, PlrFlag, WizFlag
from rom24.miniboa import terminal

logger = logging.getLogger(__name__)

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


def retire_pfile(player_name: str, dead: bool = False) -> None:
    """Remove a character's pfile for good, or keep it among the dead
    (PLAYER_DIR/dead/<Name>), where no login finds it. The stub goes first, as
    it alone makes the name an old player at con_get_name."""
    folder = pfile_dir(player_name)
    if dead:
        kept = os.path.join(settings.PLAYER_DIR, "dead", os.path.basename(folder))
        shutil.rmtree(kept, ignore_errors=True)
        os.makedirs(os.path.dirname(kept), exist_ok=True)
        os.rename(folder, kept)
        return
    try:
        os.remove(os.path.join(folder, "login.json"))
    except FileNotFoundError:
        pass
    shutil.rmtree(folder, ignore_errors=True)


# The fields a pfile holds under the engine's own names.
_SAME_NAME = (
    "name", "pwd", "short_descr", "long_descr", "description", "prompt", "lines", "sex", "level", "played", "hit",
    "max_hit", "mana", "max_mana", "move", "max_move", "gold", "silver", "exp", "act", "affected_by", "comm", "wiznet",
    "invis_level", "incog_level", "position", "practice", "train", "saving_throw", "alignment", "hitroll", "damroll",
    "armor", "wimpy", "dampen", "perm_stat", "mod_stat", "bamfin", "bamfout", "points", "true_sex", "last_level",
    "perm_hit", "perm_mana", "perm_move", "condition", "learned", "last_note", "last_idea", "last_penalty",
    "last_news", "last_changes", "inventory",
)


def _old_contents(path: str) -> list[int]:
    """What an object's last saved file says it holds."""
    try:
        return player_files.read(path, player_files.ObjectFile).contents
    except (OSError, player_files.PlayerFileError):
        return []


class Pc(living.Living):
    """A player. It adds to Living the password, title, skills learned, groups known, creation points,
    aliases and the creation (gen_data) state.
    """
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
    _char_list_name: str | None
    _pet_save: player_files.PetFile | None
    packs: dict[str, Any]  # each pack's section (rom24.sections)
    # What a pack that is off has, kept for the file: objects, skills, groups.
    waiting: list[int]
    _unknown_learned: dict[str, int]
    _unknown_groups: list[str]
    pnote: Note | None

    def __init__(self, template: str | None = None, file: player_files.PlayerFile | None = None) -> None:
        """A new character named `template`, or the one a pfile holds."""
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
        # The name instances_by_player is indexed under while this Pc is on
        # the char list (add_to_char_list/remove_from_char_list). A rename
        # after registration must not change which key gets cleaned up.
        self._char_list_name = None
        # The pfile's saved pet block (stock #PET), held until
        # nanny.con_read_motd rebuilds the pet (pet_persist.restore_pet).
        self._pet_save = None
        self.packs = sections.read("player", {})
        self.waiting = []
        self._unknown_learned = {}
        self._unknown_groups = []
        # The note/idea/penalty/news/changes post currently being composed
        # (stock ch->pnote). Never persisted -- stock never saves it either,
        # so it is lost at quit, same as stock.
        self.pnote = None
        if template or file:
            if file is None:
                self.name = cast(str, template)
                self.instancer()
            else:
                self._take(file)
                # Stock writes a fighting character as standing (save.c
                # 225-226); a pfile saved before that rule may hold either.
                self._fighting = None
                if self.position == merc.POS_FIGHTING:
                    self.position = merc.POS_STANDING
                self._read_room()
                self._read_session_fields()
                # Stock writes Act only when it is not 0 (save.c 214-215), so
                # an act of 0 reads back as load_char_obj's PLR_NOSUMMON (556).
                if not self.act:
                    self.act |= PlrFlag.NOSUMMON
                self._read_learned()
                # Stock fread_char re-adds every saved group with gn_add.
                self.load_groups(dict.fromkeys(file.groups, True))
                # Stock fread_char "Affc" (831-853) puts each affect at the
                # head of ch->affected, so a load reverses the saved list.
                self.affected.reverse()
                self._regain_offline(file.logoff)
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
                                instance_id, live_before, copies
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
                                item_id, live_before, copies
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

    def _take(self, file: player_files.PlayerFile) -> None:
        """Every field a pfile holds, as it holds it (stock save.c
        fread_char). What follows in __init__ is what stock does next."""
        for name in _SAME_NAME:
            setattr(self, name, getattr(file, name))
        self.instance_id = file.id
        self.id = file.pc_id
        self.auth = TwoFactorAuth(file.auth) if file.auth else None
        self._race = file.race
        self._clan = file.clan or ""
        self._guild = file.guild
        self._trust = file.trust
        self._title = file.title
        self._room_vnum = file.room
        self._last_login = file.last_login or 0.0
        self._last_logout = file.last_logout
        # Stock fread_char "Alias" (774-788): at most MAX_ALIAS.
        self.alias = {name: text for name, text in file.alias[: merc.MAX_ALIAS]}
        self.affected = handler_item.affects_from(file.affects)
        self.slots = equipment.Equipped(dict(file.worn))
        self._pet_save = file.pet
        self.packs = sections.read("player", file.packs)
        self.waiting = list(file.waiting)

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
        bugged and dropped. The file keeps it: its pack may be off."""
        learned = {}
        self._unknown_learned = {}
        for name, value in self.learned.items():
            if not value or value <= 0:
                continue
            sn = name if name in const.skill_table else handler_magic.skill_lookup(name)
            if sn is None:
                logger.error("BUG: Fread_char: unknown skill. %s", name)
                self._unknown_learned[name] = value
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
            and not self.is_affected(AffectFlag.POISON)
            and not self.is_affected(AffectFlag.PLAGUE)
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
        self.affected_by |= race.aff
        self.imm_flags = ImmFlag(0)
        self.imm_flags |= race.imm
        self.res_flags = ImmFlag(0)
        self.res_flags |= race.res
        self.vuln_flags = ImmFlag(0)
        self.vuln_flags |= race.vuln
        self.form = FormFlag(0)
        self.form |= race.form
        self.parts = PartFlag(0)
        self.parts |= race.parts

    def _load_pfile_object(
        self, item_id: int, live_before: set[int], copies: dict[int, int]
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
            item_id,
            self.name,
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
        free of it (close_socket again, from miniboa's on_disconnect) must
        not extract the objects this Pc now holds, or take this Pc off the
        char list or out of global_instances, though both Pcs use one id
        (wave-7 backlog Robustness 7). comm._free_unplaced_character stops
        that: it frees only the Pc that global_instances files under its
        id, which is this Pc once instance_setup runs. This method is
        defense in depth on top of that check. It empties the old Pc's
        inventory and takes its id, so the old Pc lists nothing and has no
        id: no later walk of it reaches this Pc's objects or its id.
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
        except Exception:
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
        """Does nothing. It takes any arguments and ignores them."""
        pass

    @property
    def title(self) -> str:
        """The player's title, the text shown after the name."""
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
        """The player's age in years, as the hooks.age_of hook says."""
        return hooks.age_of(self)

    # recursively adds a group given its number -- uses group_add */
    def gn_add(self, gn: const.group_type) -> None:
        """Stock skills.c gn_add: mark a group known and add each skill and group it lists, without cost."""
        self.group_known[gn.name] = True
        for i in gn.spells:
            if not i:
                break
            self.group_add(i, False)

    # recursively removes a group given its number -- uses group_remove */
    def gn_remove(self, gn: const.group_type) -> None:
        """Stock skills.c gn_remove: forget a group and everything it lists. No points come back."""
        if gn.name in self.group_known:
            del self.group_known[gn.name]

        for i in gn.spells:
            if not i:
                return
            self.group_remove(i)

    # use for processing a skill or group for addition  */
    def group_add(self, name: str, deduct: bool) -> None:
        """Stock skills.c group_add: learn a skill (at 1%) or a group by name. NPCs do nothing.
        With `deduct` the creation points go up by the guild's cost.
        """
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
                    self.points += self.guild.rating_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            return

        # now check groups */

        gn = skills.group_lookup(name)
        if gn is not None:
            if gn.name not in self.group_known:
                self.group_known[gn.name] = True
                if deduct:
                    self.points += self.guild.cost_of(gn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before

            self.gn_add(gn)  # make sure all skills in the group are known */

    # used for processing a skill or group for deletion -- no points back! */
    def group_remove(self, name: str) -> None:
        """Stock skills.c group_remove: forget a skill, or a group and its skills, by name. No points come back."""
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
        group_lookup cannot find is dropped (stock bugs it). The file keeps
        it: its pack may be off."""
        self.group_known = {}
        self._unknown_groups = []
        for name in saved:
            gn = skills.group_lookup(name)
            if gn is None:
                logger.error("BUG: Fread_char: unknown group %r for %s.", name, self.name)
                self._unknown_groups.append(name)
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
        """Stock skills.c list_group_costs: show in three columns the groups and skills the player may still buy,
        with their cost and the creation points so far.
        """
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
                and self.guild.cost_of(group) > 0  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            ):
                self.send(
                    "%-18s %-5d "
                    % (const.group_table[gn].name, self.guild.cost_of(group))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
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
                and self.guild.rating_of(skill) > 0  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            ):
                self.send("%-18s %-5d " % (skill.name, self.guild.rating_of(skill)))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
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
        """Stock skills.c list_group_chosen: show the groups and skills picked in this creation
        with their cost, then the totals.
        """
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
            if gn in gen.group_chosen and self.guild.cost_of(group) > 0:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.send("%-18s %-5d " % (group.name, self.guild.cost_of(group)))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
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
            if sn in gen.skill_chosen and self.guild.rating_of(skill) > 0:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.send("%-18s %-5d " % (skill.name, self.guild.rating_of(skill)))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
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
        """Stock skills.c parse_gen_groups: one line of the creation menu: help, add, drop, premise, list or learned.
        Gives back True when it handled the line, False for `learned` and an empty line.
        """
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

                if self.guild.cost_of(gn) < 1:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("That group is not available.\n")
                    return True

                # Close security hole */
                if gen.points_chosen + self.guild.cost_of(gn) > 300:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("You cannot take more than 300 creation points.\n")
                    return True

                self.send("%s group added\n" % gn.name)
                gen.group_chosen[gn.name] = True
                gen.points_chosen += self.guild.cost_of(gn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.gn_add(gn)
                self.points += self.guild.cost_of(gn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                return True

            sn = handler_magic.skill_lookup(argument)
            if sn is not None:
                gen = self._gen_data("parse_gen_groups add")
                sn = const.skill_table[sn]
                if sn.name in gen.skill_chosen or self.learned.get(sn.name, 0) > 0:
                    self.send("You already know that skill!\n")
                    return True

                if self.guild.rating_of(sn) < 1 or sn.spell_fun is not None:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("That skill is not available.\n")
                    return True
                # Close security hole */
                if gen.points_chosen + self.guild.rating_of(sn) > 300:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.send("You cannot take more than 300 creation points.\n")
                    return True

                self.send("%s skill added\n" % sn.name)
                gen.skill_chosen[sn.name] = True
                gen.points_chosen += self.guild.rating_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                self.learned[sn.name] = 1
                self.points += self.guild.rating_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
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
                    gen.points_chosen -= self.guild.cost_of(gn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.gn_remove(gn)
                    # Stock then loops over every group re-adding
                    # group_chosen[gn] -- the group it has just cleared -- so it
                    # re-adds nothing: a skill another chosen group also teaches
                    # stays removed.
                    self.points -= self.guild.cost_of(gn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    return True

            sn = handler_magic.skill_lookup(argument)
            if sn is not None:
                gen = self._gen_data("parse_gen_groups drop")
                if sn in gen.skill_chosen:
                    sn = const.skill_table[sn]
                    self.send("Skill dropped.\n")
                    del gen.skill_chosen[sn.name]
                    gen.points_chosen -= self.guild.rating_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                    self.learned.pop(sn.name, None)
                    self.points -= self.guild.rating_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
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
        """One may learn from a use of ``sn``. A pack may answer
        (hooks.improve_skill); stock's is stock_check_improve."""
        hooks.improve_skill(self, sn if isinstance(sn, str) else sn.name, success, multiplier)

    def stock_check_improve(self, sn: str, success: bool, multiplier: int) -> None:
        """Stock skills.c check_improve 923-980."""
        if self.is_npc():
            return
        skill = const.skill_table[sn]
        guild = cast("const.Guild", self.guild)  # a Pc has one once creation chose it (nanny CON_GET_NEW_CLASS)

        if (
            self.level < guild.level_of(skill)
            or guild.rating_of(skill) == 0
            or self.learned.get(skill.name, 0) == 0
            or self.learned[skill.name] == 100
        ):
            return  # skill is not known */

        # check to see if the character has a chance to learn */
        chance = 10 * const.int_app[self.stat(merc.STAT_INT)].learn
        chance = game_utils.c_div(chance, multiplier * guild.rating_of(skill) * 4)
        chance += self.level

        if game_utils.number_range(1, 1000) > chance:
            return

        # now that the character has a CHANCE to learn, see if they really have */

        if success:
            chance = max(5, min(100 - self.learned[skill.name], 95))
            if game_utils.number_percent() < chance:
                self.send("You have become better at %s!\n" % skill.name)
                self.learned[skill.name] += 1
                update.gain_exp(self, 2 * guild.rating_of(skill))
        else:
            chance = max(5, min(game_utils.c_div(self.learned[skill.name], 2), 30))
            if game_utils.number_percent() < chance:
                self.send(
                    "You learn from your mistakes, and your %s skill improves.\n"
                    % skill.name
                )
                self.learned[skill.name] += game_utils.number_range(1, 3)
                self.learned[skill.name] = min(self.learned[skill.name], 100)
                update.gain_exp(self, 2 * guild.rating_of(skill))

    # Npc.interpret runs Pc.interpret, which calls this, for a mob too.
    def check_social(ch: Living, command: str, argument: str) -> bool:
        """Stock interp.c check_social: run the first social whose name starts with the command.
        Gives back False when there is none. A dead, hurt, stunned or sleeping character is refused first (snore is
        allowed asleep).
        """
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
        if not ch.is_npc() and ch.comm & CommFlag.NOEMOTE:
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
                and not victim.is_affected(AffectFlag.CHARM)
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
        self.affected_by &= ~AffectFlag.HIDE

        # Implement freeze command.
        if not self.is_npc() and self.act & PlrFlag.FREEZE:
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
            (not self.is_npc() and self.act & PlrFlag.LOG)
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
                WizFlag.SECURE,
                0,
                self.trust,
            )
            logger.info(log_buf)
        if self.desc and self.desc.snoop_by:
            # Stock interp.c 449-451: the snooper gets the line as typed.
            self.desc.snoop_by.send("% ")
            self.desc.snoop_by.send(terminal.as_typed(logline))
            self.desc.snoop_by.send("\n")
        reason = hooks.command_refusal(
            self, cmd.name if cmd else "", cmd.position if cmd else merc.POS_DEAD, argument.lstrip()
        )
        if reason:
            self.send(reason + "\n")
            return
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

    def _object_files(self) -> list[tuple[str, player_files.ObjectFile]]:
        """Every object this character's pfile holds, nested ones too: the
        path and the row of each one's file."""
        files = []
        seen: set[int | None] = set()
        stack = self._pfile_objects()
        while stack:
            item = stack.pop()
            if item.instance_id in seen:
                continue
            seen.add(item.instance_id)
            path, row = item.file(self.true_name, lambda obj: handler_item.pfile_keeps(self, obj))
            files.append((path, row))
            stack += [instance.items[i] for i in row.contents]
        return files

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

    def file(self, path: str) -> player_files.PlayerFile:
        """This character's player.json (stock save.c fwrite_char 164-327).
        PlayerFileError when a value is wrong."""
        # Room (197-201): was_in_room's vnum while the character idles in
        # limbo, else its own room; 3001 in no room at all.
        room = self.in_room
        if room is not None and room.vnum == merc.ROOM_VNUM_LIMBO and self.was_in_room is not None:
            room = self.was_in_room
        kept = self._pfile_object_ids()
        # The #PET block is in the same file. A pet not yet rebuilt (a save
        # between the pfile load and the MOTD) keeps its loaded block: stock
        # has already built that pet by then.
        pet = pet_persist.pet_file(self, path) or self._pet_save
        fields: dict[str, object] = {name: getattr(self, name) for name in _SAME_NAME if name != "played"}
        # An object the pfile does not hold (pfile_keeps) leaves the list, and
        # its slot empty.
        # The file keeps one's own name, whatever others see now (true_name).
        fields["name"] = self.true_name
        fields["inventory"] = [i for i in self.inventory if i in kept]
        # Gold and Silv are 0 unless positive (205-212).
        fields["gold"] = max(self.gold, 0)
        fields["silver"] = max(self.silver, 0)
        # A fighting character is saved standing (225-226).
        if self.position == merc.POS_FIGHTING:
            fields["position"] = merc.POS_STANDING
        # A skill only when it is learned (291-298).
        fields["learned"] = self._unknown_learned | {sn: v for sn, v in self.learned.items() if v > 0}
        return player_files.make(
            player_files.PlayerFile,
            path,
            **fields,
            format=player_files.FORMAT,
            id=self.instance_id,
            pc_id=self.id,
            auth=self.auth.key if self.auth else None,
            race=self._race,
            clan=self._clan or None,
            guild=self._guild or const.first_guild().name,  # new_char leaves class 0
            trust=self._trust,
            title=self._title,
            room=room.vnum if room is not None else merc.ROOM_VNUM_TEMPLE,
            # The total so far: the clock starts again at the next load
            # (logon), and self.played stays as it is, so a second save in
            # this session does not count the time twice.
            played=self.played + int(merc.current_time - self.logon),
            alias=[[name, text] for name, text in self.alias.items()],
            groups=[name for name, known in self.group_known.items() if known] + self._unknown_groups,
            waiting=self.waiting,
            last_login=self._last_login,
            last_logout=self._last_logout,
            # LogO (173): fread_char's End reads it to give back hit, mana
            # and move for the time away.
            logoff=int(merc.current_time),
            affects=handler_item.affect_rows(self.affected),
            worn={slot: item_id for slot, item_id in self.equipped.items() if item_id in kept},
            pet=pet,
            packs=sections.write(self.packs),
        )

    def login_file(self, path: str) -> player_files.LoginFile:
        """What the login prompt needs before the whole pfile loads."""
        return player_files.make(
            player_files.LoginFile,
            path,
            format=player_files.FORMAT,
            name=self.true_name,
            pwd=self.pwd,
            auth=self.auth.key if self.auth else None,
            is_immortal=self.is_immortal(),
            is_banned=bool(self.act & PlrFlag.DENY),
            # BAN_PERMIT's exemption, read at con_get_name's password gate.
            is_permit=bool(self.act & PlrFlag.PERMIT),
            id=self.instance_id,
            last_login=self._last_login,
            last_logout=self._last_logout,
        )

    @classmethod
    def load_stub(cls, player_name: str) -> player_files.LoginFile | None:
        """The login stub, or None when there is no such player. A stub that
        cannot be read raises: the name is taken."""
        path = os.path.join(pfile_dir(player_name), "login.json")
        return player_files.read(path, player_files.LoginFile) if os.path.isfile(path) else None

    def save(self, logout: bool = False, force: bool = False) -> None:
        """Stock save.c save_char_obj (106-157) writes the whole character
        on every call. The port skipped a save within SAVE_LIMITER (300 s)
        of the last one unless it was forced, so a caller that did not
        force it (do_password, do_steal, the authenticator, the first
        player's promotion) could lose its change. `force` no longer
        matters here; it stays for the callers."""
        pathname = pfile_dir(self.true_name)
        player_path = os.path.join(pathname, "player.json")
        login_path = os.path.join(pathname, "login.json")
        # Every row is made and checked before the first file is written, so
        # a wrong value leaves the old pfile whole.
        objects = self._object_files()
        player = self.file(player_path)
        login = self.login_file(login_path)

        # Stock writes the whole pfile to TEMP_FILE and renames it over the
        # old one (save.c 136-155), so a save cut short leaves the last
        # whole pfile. The port's pfile is several files: player.json lists
        # the carried objects, and each object's file lists what it holds.
        # Write the object files first (stock fwrite_obj, 145-147), then
        # player.json, the commit point, then the login stub, which is read
        # from player.json's values. Until then a container's file also keeps
        # what its old file held and now lies elsewhere: a save cut short may
        # leave an object listed twice (the first holder loads it), but never
        # in no list. Only then are those containers written as they are, and
        # the files of objects no longer carried removed.
        kept = {file.id for _path, file in objects} | handler_item.files_of(self.true_name, self.waiting).keys()
        lost_some: list[tuple[str, player_files.ObjectFile]] = []
        for path, file in objects:
            moved = [number for number in _old_contents(path) if number in kept and number not in file.contents]
            if moved:
                lost_some.append((path, file))
                file = file.model_copy(update={"contents": file.contents + moved})
            player_files.write(path, file)
        player_files.write(player_path, player)
        player_files.write(login_path, login)
        for path, file in lost_some:
            player_files.write(path, file)

        # Stock rewrites the one pfile, so it holds only what this save
        # wrote. Remove the file of every object it did not write (one the
        # character dropped, sold or gave away since the last save).
        inventory_dir = os.path.join(pathname, "inventory")
        if os.path.isdir(inventory_dir):
            for fname in os.listdir(inventory_dir):
                stem = fname[: -len("-item.json")]
                if fname.endswith("-item.json") and stem.isdigit() and int(stem) not in kept:
                    try:
                        os.remove(os.path.join(inventory_dir, fname))
                    except FileNotFoundError:
                        pass
    @classmethod
    def load(cls, player_name: str) -> Pc | None:
        """The character a pfile holds, or None when there is no such file.
        A wrong file, its own or an object's, raises before anything is made
        (player_files.PlayerFileError)."""
        path = os.path.join(pfile_dir(player_name), "player.json")
        if not os.path.isfile(path):
            logger.error("Could not open player file for %s", player_name)
            return None
        logger.info("Loading %s player data", player_name)
        file = player_files.read(path, player_files.PlayerFile)
        objects = handler_item.files_of(player_name, [*file.inventory, *file.worn.values(), *file.waiting])
        # One whose vnum no area has is not made (stock fread_obj frees it).
        # Its pack may be off, or its area have a mistake, so its file waits.
        lost = {number for number, row in objects.items() if row.vnum not in instance.item_templates}
        inside = {number for holder in lost for number in objects[holder].contents}
        if lost:
            logger.error("%s has objects that no area has now. They wait in the player's files: %s", player_name, sorted(lost))
        back = [number for number in file.waiting if number not in lost]
        ch = cls(file=file.model_copy(update={"inventory": file.inventory + back, "waiting": sorted(lost - inside)}))
        ch._last_login = time.time()
        ch._last_logout = None
        # Stock sets ch->logon = current_time where a connection starts
        # playing a character (db.c clear_char / recycle.c): here, where the
        # pfile comes back in at login.
        ch.logon = merc.current_time
        return ch
