"""Wave 3, Task 3: small stock divergences (backlog items 6-14).

Each test cites the stock function it protects. Stock source lives under
.superpowers/ref/rom24b6/src/.
"""
from types import MethodType

from rom24 import (
    comm,
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    handler_pc,
    hotfix,
    instance,
    merc,
    nanny,
    object_creator,
    pet_persist,
    shop_utils,
    update,
)
from rom24.miniboa.telnet import TelnetClient

from helpers import make_pc, run, spawn_item, spawn_mob, _room
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _create_and_quit,
    _create_to,
    _gone,
    _type,
    new_login,
)


def test_say_spell_npc_caster_matches_mage_pc(discord, booted_world):
    """magic.c say_spell (~line 199): act((!IS_NPC(rch) && ch->class==rch->class)
    ? buf : buf2, ...). buf is the real spell name; buf2 is the disguised
    incantation. An NPC's class field defaults to 0 (mage) in stock, so a
    switched NPC caster compares as class mage. A mage PC listener (class
    match, and not an NPC) hears the real name."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    caster = spawn_mob(3068, room)  # any mob template; NPC, no guild set
    mage_pc = make_pc(name="Mage1", guild="mage", room_vnum=merc.ROOM_VNUM_SCHOOL)
    warrior_pc = make_pc(name="War1", guild="warrior", room_vnum=merc.ROOM_VNUM_SCHOOL)

    spell = const.skill_table["fireball"]

    mage_pc.captured.clear()
    warrior_pc.captured.clear()
    handler_magic.say_spell(caster, spell)

    mage_text = "".join(mage_pc.captured)
    warrior_text = "".join(warrior_pc.captured)

    assert "fireball" in mage_text, mage_text
    assert "fireball" not in warrior_text, warrior_text


class _StubDesc:
    """Just enough of a descriptor for comm.check_reconnect's fConn=True
    branch: a bindable send, a connected-state setter, and a host."""

    def __init__(self):
        self.sent = []
        self.host = "test@host"
        self.character = None
        self.original = None

    def send(self, text):
        self.sent.append(text)

    def set_connected(self, state):
        self.connected = state


def test_check_reconnect_binds_the_newer_link_dead_pc(discord, booted_world):
    """comm.c check_reconnect walks char_list, which is built newest-
    first: a new character links at the head, in CON_READ_MOTD
    (comm.c:2074-2075) or create_mobile (db.c:1737-1738) -- not in
    char_to_room (handler.c), which only places a character in a room.
    Two link-dead Pcs sharing a name: stock's reconnect finds the newer
    one first. The port walked instance.players in insertion
    (oldest-first) order."""
    older = make_pc(name="Dupe", room_vnum=merc.ROOM_VNUM_SCHOOL)
    older.desc = None  # link-dead
    instance.players[older.instance_id] = older

    newer = make_pc(name="Dupe", room_vnum=merc.ROOM_VNUM_SCHOOL)
    newer.desc = None  # link-dead
    instance.players[newer.instance_id] = newer

    try:
        d = _StubDesc()
        d.character = type("Dummy", (), {"name": "Dupe", "pwd": None, "auth": None})()

        found = comm.check_reconnect(d, "Dupe", True)

        assert found is True
        assert d.character is newer
        assert older.desc is None
    finally:
        instance.players.pop(older.instance_id, None)
        instance.players.pop(newer.instance_id, None)
        for pc in (older, newer):
            if pc.instance_id in instance.characters:
                pc.extract(True)


def test_wait_decrements_for_a_character_still_in_the_nanny(
    new_login, discord, monkeypatch
):
    """comm.c game_loop: `if (d->character != NULL && d->character->wait >
    0) --d->character->wait;` walked over descriptor_list, every pulse,
    for every connection with a character -- including one still in the
    nanny (CON_READ_MOTD here hasn't run yet, so it isn't on char_list /
    instance.characters). The port's countdown walked instance.characters
    only, so a character waiting at the MOTD never had wait or daze
    decremented until after it logged all the way in.

    Wave 4 Task 1: the countdown now runs in the input pass (comm.c
    game_loop_unix 750-757), so the pulse here is one comm.game_pulse()."""
    d = new_login
    try:
        name = "Nlwaiter"
        _create_and_quit(d, name)
        d2 = _connect()
        _type(d2, name)
        _type(d2, "secret1")
        assert d2.is_connected(nanny.con_read_motd)
        ch = d2.character
        assert ch.instance_id not in instance.characters

        ch.wait = 5
        ch.daze = 3
        # Pin every pulse counter so this single pass fires nothing but
        # the descriptor countdown itself: update.pulse_once decrements the
        # REAL module-level pulse_area/npc/violence/point/music counters,
        # and at <= 0 each one runs a real subsystem update (area_update,
        # npc_update, violence_update, char_update/weather_update/
        # item_update, song_update) against the live world. aggr_update
        # runs every pass unconditionally. Same pattern as
        # test_error_boundaries.py's one_pulse fixture.
        monkeypatch.setattr(update, "pulse_area", 999)
        monkeypatch.setattr(update, "pulse_npc", 999)
        monkeypatch.setattr(update, "pulse_violence", 999)
        monkeypatch.setattr(update, "pulse_point", 999)
        monkeypatch.setattr(update, "pulse_music", 999)
        monkeypatch.setattr(hotfix, "poll_files", lambda: None)
        monkeypatch.setattr(update, "aggr_update", lambda: None)

        comm.game_pulse()

        assert (ch.wait, ch.daze) == (4, 2)
        assert discord.drain() == []
    finally:
        _type(d2, "")  # finish login so teardown can find/extract ch normally
        _gone(d2.character)


def test_timer_resets_for_any_connection_state_on_input(discord, booted_world, monkeypatch):
    """Fix round 1, minor item 10: comm.c:737-738 resets
    d->character->timer = 0 whenever input arrives, at ANY connection
    state -- not gated to CON_PLAYING. The port reset it only inside
    _process_descriptor's CON_PLAYING branch, after the command ran.
    con_read_motd always finishes login in the one line it reads
    (transitioning to CON_PLAYING before that check runs), so it cannot
    isolate the gap; con_get_new_race -> con_get_new_sex (mid-creation,
    never CON_PLAYING) can."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    d = _connect()
    _create_to(d, "Nltimerrace", "con_get_new_race")
    ch = d.character
    ch.timer = 7

    # Input arrives at con_get_new_race. Task 13: the reset comes from the
    # bytes arriving (comm.c 736-738), so they go in through receive().
    d.receive(b"human\r\n")
    comm.process_input()

    assert d.is_connected(nanny.con_get_new_sex)  # still mid-creation, not playing
    assert ch.timer == 0
    assert discord.drain() == []
    _gone(d.character)


class _SwitchDesc:
    """Descriptor stand-in that comm._process_descriptor can drive, with
    .character (the active body) and .original (the switching Pc) set the
    way do_switch sets them."""

    def __init__(self, line, character, original):
        self.active = True
        self.command_list = [line]
        self.cmd_ready = True
        self.character = character
        self.original = original
        self.snoop_by = None
        self.sent = []
        self.send_buffer = ""
        self.connected = MethodType(nanny.con_playing, self)

    def is_connected(self, state):
        return self.connected == MethodType(state, self)

    def get_command(self):
        cmd = self.command_list.pop(0) if self.command_list else None
        self.cmd_ready = bool(self.command_list)
        return cmd

    def send(self, text):
        self.sent.append(text)


def test_process_descriptor_resets_switched_mobs_timer(discord, booted_world, monkeypatch):
    """comm.c game_loop resets d->character->timer = 0 (lines ~550, 738),
    not CH(d) (d->original while switched). The port used handler_ch.CH(d),
    so a switched immortal typing kept resetting the ORIGINAL's timer
    instead of the controlled mob's -- the mob it is actually puppeting
    could still idle out. (Task 13: the reset is in the input pass, when
    bytes arrive, so the test drives comm.process_input.)"""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    imm = make_pc(name="Switcherimm", guild="mage", room_vnum=merc.ROOM_VNUM_SCHOOL)
    imm.trust = merc.MAX_LEVEL
    mob = spawn_mob(3068, room)
    mob.send = lambda text: None

    d = _SwitchDesc("look", character=mob, original=imm)
    mob.desc = d
    imm.desc = d

    mob.timer = 5
    imm.timer = 7
    d.bytes_received = len("look\r\n")  # the line's bytes came this pass
    monkeypatch.setattr(merc, "descriptor_list", [d])

    comm.process_input()

    assert mob.timer == 0
    assert imm.timer == 7
    assert discord.drain() == []


def test_do_prompt_all_sets_the_stock_default_prompt(discord, booted_world):
    """act_info.c do_prompt: `if(!strcmp(argument,"all")) strcpy(buf,
    "<%hhp %mm %vmv> ")`. strcmp is case-sensitive, so only the exact
    word "all" sets the default; any other case is a literal custom
    prompt. The port compared with argument.lower() == "all", so
    `prompt ALL` wrongly set the default prompt too, instead of the
    literal string "ALL"."""
    pc = make_pc(name="Promptee", room_vnum=merc.ROOM_VNUM_SCHOOL)

    pc.captured.clear()
    run(pc, "prompt all")
    assert pc.prompt == "<%hhp %mm %vmv> "
    assert "Prompt set to <%hhp %mm %vmv> \n" in "".join(pc.captured)

    pc.captured.clear()
    run(pc, "prompt ALL")
    assert pc.prompt == "ALL ", repr(pc.prompt)


def test_do_prompt_suffix_space_rule(discord, booted_world):
    """act_info.c do_prompt:889-890: `if (str_suffix("%c",buf))
    strcat(buf," ");`. str_suffix (db.c ~3223-3234) returns TRUE when
    "%c" is NOT a (case-insensitive) suffix of buf -- so stock appends a
    trailing space UNLESS the prompt already ends in "%c". The port had
    this backwards (appended a space only when it DID end in "%c")."""
    pc = make_pc(name="Promptsuffix", room_vnum=merc.ROOM_VNUM_SCHOOL)

    run(pc, "prompt <%h>%c")
    assert pc.prompt == "<%h>%c", repr(pc.prompt)  # unchanged: already ends in %c

    run(pc, "prompt <%h>")
    assert pc.prompt == "<%h> ", repr(pc.prompt)  # space appended: does not end in %c

    # Fix round 2, item C: do_prompt.py:34's `.lower()` had no test.
    # Stock str_cmp (str_suffix's comparison) ignores case, so an
    # uppercase "%C" suffix must be treated the same as "%c": unchanged.
    run(pc, "prompt <%h>%C")
    assert pc.prompt == "<%h>%C", repr(pc.prompt)  # unchanged: already ends in %C (case-insensitive)


def test_command_source_resolves_the_real_command_file(
    command, command_source, booted_world, monkeypatch
):
    """Fix round 2, item D (found by Task 5): tests/conftest.py's
    command_source called inspect.getsourcefile on a command's do_fun.
    That function is api._command_shim's ctx-shim closure, so it always
    resolves to src/rom24/api.py -- never the command's real file. The
    5 `"Known broken" not in command_source(name)` checks in
    tests/test_info_cmds.py could never fail. Fixed by pulling the real
    function back out of the shim's closure cell first.
    (tools/stock_audit/function_inventory.py resolves the shim another
    way: by its __name__, which is copied from the real function.)"""
    import inspect
    import os
    import tempfile

    src = command_source("time")
    assert "def do_time" in src, "must be do_time.py's own source, not api.py's"
    assert "Known broken" not in src  # sanity: the real check, unmutated

    # Prove the check can actually fail: splice the marker into the
    # resolved file's content, in a scratch copy (tempfile, never the
    # tracked do_time.py) that monkeypatched inspect.getsourcefile
    # redirects to for THIS ONE path.
    fn = command("time")
    real_fn = fn.__closure__[fn.__code__.co_freevars.index("func")].cell_contents
    real_path = inspect.getsourcefile(real_fn)
    with open(real_path) as f:
        real_text = f.read()

    with tempfile.NamedTemporaryFile(
        mode="w", suffix="_do_time_mutated.py", delete=False
    ) as tmp:
        tmp.write(real_text + "\n# Known broken: marker spliced in for this RED proof\n")
        mutated_path = tmp.name

    real_getsourcefile = inspect.getsourcefile

    def _redirect(obj):
        path = real_getsourcefile(obj)
        return mutated_path if path == real_path else path

    monkeypatch.setattr(inspect, "getsourcefile", _redirect)
    try:
        assert "Known broken" in command_source("time"), (
            "the fixture must reflect the real file's content, not a cached/wrong one"
        )
    finally:
        os.remove(mutated_path)


def test_char_update_quits_only_the_oldest_idle_character(discord, booted_world):
    """update.c char_update: `if (ch->timer > 30) ch_quit = ch;` inside a
    for-loop over char_list (newest-first), with no break -- the LAST
    overwrite wins. Walking newest-first and overwriting at every match
    means the final ch_quit is the OLDEST-login character among the
    matches (the last one the loop visits). Only that one char_quit is
    quit, once, after the loop (`if (ch == ch_quit) do_function(ch,
    do_quit)`). The port appended every idle match to a list and quit all
    of them."""
    older = make_pc(name="Idleold", room_vnum=merc.ROOM_VNUM_SCHOOL)
    newer = make_pc(name="Idlenew", room_vnum=merc.ROOM_VNUM_SCHOOL)
    older.timer = 31
    newer.timer = 31
    try:
        update.char_update()

        assert older.instance_id not in instance.characters, "oldest idle char must quit"
        assert newer.instance_id in instance.characters, "only the oldest idle char quits"
        assert discord.drain() == []
    finally:
        for pc in (older, newer):
            if pc.instance_id in instance.characters:
                run(pc, "quit")


class _FakeSock:
    def __init__(self, fileno=-1):
        self.sent = []
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


def _playing_client(pc, fileno):
    d = TelnetClient(_FakeSock(fileno), ("127.0.0.1", 4000 + fileno))
    comm.init_descriptor(d)
    d.send_buffer = ""
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    return d


def test_close_socket_skips_link_death_spam_while_rebooting(
    monkeypatch, booted_world, discord
):
    """comm.c close_socket: `if (dclose->connected==CON_PLAYING &&
    !merc_down) { act("$n has lost $s link."); wiznet("Net death has
    claimed $N."); }` -- stock's own comment: "cut down on wiznet spam
    when rebooting". comm.done is the port's merc_down (game_loop's
    `while not done` mirrors stock's `while (!merc_down)`). The port's
    close_socket ran act/wiznet unconditionally, so a reboot closing
    every connection would spam every room and every WIZ_LINKS immortal
    once per connected player."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    imm = make_pc(name="Rebootimm", room_vnum=merc.ROOM_VNUM_SCHOOL, level=merc.MAX_LEVEL)
    victim = make_pc(name="Rebootvictim", room_vnum=merc.ROOM_VNUM_SCHOOL)
    # The immortal gets a real descriptor (wiznet walks descriptor_list) but
    # keeps make_pc's capturing send, so the test can read what it saw.
    d_imm = TelnetClient(_FakeSock(1), ("127.0.0.1", 4001))
    comm.init_descriptor(d_imm)
    d_imm.send_buffer = ""
    d_imm.character = imm
    imm.desc = d_imm
    d_imm.set_connected(nanny.con_playing)
    imm.wiznet.set_bit(merc.WIZ_ON)
    imm.wiznet.set_bit(merc.WIZ_LINKS)
    d_victim = _playing_client(victim, fileno=2)

    imm.captured.clear()
    monkeypatch.setattr(comm, "done", True)
    try:
        comm.close_socket(d_victim)

        seen = "".join(imm.captured)
        assert "has lost" not in seen, seen
        assert "Net death" not in seen, seen
        assert discord.drain() == []
    finally:
        for pc in (imm, victim):
            if pc.instance_id in instance.characters:
                pc.extract(True)


def test_process_output_sends_no_prompt_while_rebooting(
    discord, booted_world, monkeypatch
):
    """Fix round 1, minor item 11: stock process_output (comm.c:1224,
    1226) guards BOTH the paging prompt and the battle/normal prompt
    with `!merc_down`. The port had neither check, so a prompt could
    still be sent while the mud is rebooting (comm.done here)."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Promptreboot", room_vnum=merc.ROOM_VNUM_SCHOOL)
    d = _playing_client(pc, fileno=3)
    d.fcommand = True

    monkeypatch.setattr(comm, "done", False)
    d.socket_send()
    assert d.sock.sent, "control case: a prompt should send while not rebooting"

    d.sock.sent.clear()
    d.fcommand = True
    monkeypatch.setattr(comm, "done", True)
    d.socket_send()

    assert d.sock.sent == [], d.sock.sent
    assert discord.drain() == []
    pc.extract(True)


def test_process_output_sends_no_paging_prompt_while_rebooting(
    discord, booted_world, monkeypatch
):
    """Fix round 2, item B: the paging-prompt guard itself (comm.py
    ~182, `not done and`) had no test -- only the battle/normal prompt
    branch (the `elif`) was exercised in round 1. With paged text
    pending (d.showstr_point set, so _paging(d) is True) and comm.done
    = True, stock's "[Hit Return to continue]" banner must not reach
    the socket."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Pagereboot", room_vnum=merc.ROOM_VNUM_SCHOOL)
    d = _playing_client(pc, fileno=4)
    d.showstr_point = "pending page text"
    d.fcommand = True

    monkeypatch.setattr(comm, "done", False)
    d.socket_send()
    assert any(b"Hit Return" in chunk for chunk in d.sock.sent), (
        "control case: the paging prompt should send while not rebooting"
    )

    d.sock.sent.clear()
    d.showstr_point = "pending page text"
    d.fcommand = True
    monkeypatch.setattr(comm, "done", True)
    d.socket_send()

    assert not any(b"Hit Return" in chunk for chunk in d.sock.sent), d.sock.sent
    assert discord.drain() == []
    pc.extract(True)


def test_pet_round_trip_matches_stocks_duplicate_innate_affect(
    discord, booted_world, monkeypatch
):
    """Investigated, no fix: save.c fwrite_pet writes every valid-skill
    affect on pet->affected (no filter distinguishing the auto ones
    create_mobile adds for an innate AFF_HASTE/SANCTUARY/PROTECT_EVIL/
    PROTECT_GOOD flag, db.c ~1643-1689). fread_pet's AffD/Affc case links
    each saved affect straight onto pet->affected with no dedupe (no
    affect_join, no IS_AFFECTED guard, handler.c affect_to_char is never
    called for it). A pet whose TEMPLATE carries one of those innate
    flags genuinely gets a doubled affect LIST entry after one save/load
    round trip in real stock -- a stock quirk, not a port bug. The
    port's pet_persist.restore_pet reproduces the same net result:
    create_mobile adds one entry (via affect_add, which does call
    affect_modify and so applies the stat bonus once), then
    `pet.affected.extend(saved)` appends the saved duplicate with no
    affect_modify call -- a second list entry, but no second stat
    application. This test locks in that parity; it is not expected to
    fail against the current code."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    owner = make_pc(name="Pettamer", room_vnum=merc.ROOM_VNUM_SCHOOL)
    template = instance.npc_templates[3068]
    monkeypatch.setattr(
        template.affected_by, "bits", template.affected_by.bits | merc.AFF_HASTE
    )

    pet = object_creator.create_mobile(template)
    room.put(pet)
    assert sum(1 for a in pet.affected if a.type == "haste") == 1
    dex_after_create = pet.mod_stat[merc.STAT_DEX]

    owner.pet = pet.instance_id
    block = pet_persist.pet_block(owner)
    assert any(a.type == "haste" for a in block["affected"])

    pet.extract(True)  # simulate quit: the old live pet goes away
    owner._pet_save = block
    pet_persist.restore_pet(owner)
    new_pet = instance.characters[owner.pet]

    try:
        haste_entries = [a for a in new_pet.affected if a.type == "haste"]
        assert len(haste_entries) == 2, haste_entries
        # The duplicate list entry is a raw copy, never passed back through
        # affect_modify (stock's fread_pet link does the same), so the dex
        # bonus is not doubled.
        assert new_pet.mod_stat[merc.STAT_DEX] == dex_after_create
        assert discord.drain() == []
    finally:
        new_pet.extract(True)
        if owner.instance_id in instance.characters:
            run(owner, "quit")


def test_extract_a_renamed_live_pc_does_not_raise(discord, booted_world):
    """handler_pc.Pc.remove_from_char_list indexed instances_by_player by
    self.name at removal time. A rename after registration (self.name
    changed, but instances_by_player still keys the original name to
    this instance_id) made remove_from_char_list -- and so
    instance_destructor, called from Living.extract -- raise KeyError
    looking up the NEW name, which was never registered. Stock has no
    such failure mode (char_list is a linked list keyed by nothing);
    the fix remembers the name this id was actually filed under."""
    pc = make_pc(name="Beforename", room_vnum=merc.ROOM_VNUM_SCHOOL)
    pc.add_to_char_list()  # the real CON_READ_MOTD registration path
    assert instance.instances_by_player["Beforename"] == [pc.instance_id]

    pc.name = "Afterrename"  # eg. a wizard rename tool changing self.name

    pc.extract(True)  # must not raise KeyError/ValueError

    assert pc.instance_id not in instance.characters
    assert pc.instance_id not in instance.players
    assert instance.instances_by_player.get("Beforename", []) == []
    assert instance.instances_by_player.get("Afterrename", []) == []
    assert discord.drain() == []


def test_char_list_name_is_not_saved_to_the_pfile(discord, booted_world):
    """Fix round 1, minor item 5: _char_list_name (added for item 9) is
    port-internal bookkeeping with no stock counterpart; it must not be
    written to player.json."""
    pc = make_pc(name="Nosavefield", room_vnum=merc.ROOM_VNUM_SCHOOL)
    pc.add_to_char_list()

    import os

    pc.save(force=True)
    path = os.path.join(handler_pc.pfile_dir(pc.name), "player.json")
    try:
        with open(path) as f:
            js = f.read()
        assert "_char_list_name" not in js, js
    finally:
        pc.extract(True)
        import shutil

        shutil.rmtree(handler_pc.pfile_dir(pc.name), ignore_errors=True)
    assert discord.drain() == []


LONGSWORD = 3022
BAG = 3032  # an open container


def test_get_item_from_container_works(discord, booted_world):
    """act_obj.c do_get's container branch: `obj = get_obj_list(ch, arg1,
    container->contains); if (obj == NULL) { act(...); return; } get_obj
    (ch, obj, container);`. The port's `if not item is None:` was
    inverted: a real match raised "I see nothing like that in the
    <container>." and returned, and a genuine miss called get_item with
    item=None (instead of reporting the miss)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Getter", room_vnum=merc.ROOM_VNUM_SCHOOL)
    bag = spawn_item(BAG, room)
    sword = spawn_item(LONGSWORD, bag)

    out = run(pc, "get sword bag")

    assert sword.instance_id in pc.inventory, out
    assert sword.instance_id not in bag.inventory
    assert discord.drain() == []


def test_get_room_treats_allworthy_as_a_literal_name_not_an_all_form(
    discord, booted_world
):
    """Fix round 1, minor item 8: do_get.py's room branch (no container)
    used `arg1.startswith("all")`, so a literal item name like
    "allworthy" counted as an "all"/"all.x" form (act_obj.c:216's rule
    is `str_cmp(arg1,"all") && str_prefix("all.",arg1)` -- only exactly
    "all", or "all."-prefixed). With two identical "allworthy sword"
    items on the ground, the broken "all" scan swept up BOTH; the fixed
    single-item lookup takes exactly one."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Getallworthy", room_vnum=merc.ROOM_VNUM_SCHOOL)
    first = spawn_item(LONGSWORD, room)
    first.name = "allworthy sword"
    second = spawn_item(LONGSWORD, room)
    second.name = "allworthy sword"

    out = run(pc, "get allworthy")

    picked_up = sum(1 for i in pc.inventory if i in (first.instance_id, second.instance_id))
    assert picked_up == 1, out
    assert discord.drain() == []


def test_get_missing_item_from_container_reports_the_miss(discord, booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Getmiss", room_vnum=merc.ROOM_VNUM_SCHOOL)
    bag = spawn_item(BAG, room)

    out = run(pc, "get nonexistent bag")

    assert "I see nothing like that in the bag" in out, out
    assert discord.drain() == []


def test_get_all_from_container_works(discord, booted_world):
    """'get all <container>' / 'get all.obj <container>' -- act_obj.c
    do_get's second container branch, unaffected by the inverted check
    (which only guarded the single-item path) but exercised here for
    full container-branch coverage, as the brief asks."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Getall", room_vnum=merc.ROOM_VNUM_SCHOOL)
    bag = spawn_item(BAG, room)
    sword = spawn_item(LONGSWORD, bag)

    out = run(pc, "get all bag")

    assert sword.instance_id in pc.inventory, out
    assert discord.drain() == []


def test_get_all_dot_item_from_container_works(discord, booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Getalldot", room_vnum=merc.ROOM_VNUM_SCHOOL)
    bag = spawn_item(BAG, room)
    sword = spawn_item(LONGSWORD, bag)

    out = run(pc, "get all.sword bag")

    assert sword.instance_id in pc.inventory, out
    assert discord.drain() == []


# --- Item 11 (widened by the controller during review of Task 2): ---
# --- get_char_room/get_char_world/get_item_world have the same count- ---
# --- only-visible-matches bug as get_item_list, living.py ~716-852. ---


def test_get_char_room_skips_an_invisible_newer_match(discord, booted_world):
    """handler.c get_char_room (2012-2031): `if (!can_see(ch,rch) ||
    !is_name(arg,rch->name)) continue; if (++count==number) return rch;`
    -- count only visible matches, in room order. The port built the
    full name-match list (room order = newest-first since Task 2) and
    indexed into it, can_see-checking only the one it picked: a newer
    invisible 'guard' sits first and hid the older, visible one."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Roomseer", room_vnum=merc.ROOM_VNUM_SCHOOL)
    visible = spawn_mob(3068, room)
    invisible = spawn_mob(3068, room)  # arrives after -- newest, listed first
    invisible.affected_by.set_bit(merc.AFF_INVISIBLE)

    found = pc.get_char_room("guard")

    assert found is visible, found
    assert discord.drain() == []


def test_get_char_room_zero_number_returns_none(discord, booted_world):
    """`0.x` returns None: the count-while-scanning loop starts at 1 and
    only climbs, so it can never equal 0. Negative numbers are a separate
    concern (game_utils.number_argument cannot produce one today --
    Task 18)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Roomzero", room_vnum=merc.ROOM_VNUM_SCHOOL)
    spawn_mob(3068, room)

    assert pc.get_char_room("0.guard") is None
    assert discord.drain() == []


def test_get_char_world_skips_an_invisible_newer_match(discord, booted_world):
    """handler.c get_char_world (2040-2062): same count-only-visible-
    matches rule, over char_list, skipped for the current room (already
    handled by get_char_room). This port iterates instance.characters by
    ascending instance id (oldest-first, a separate world-order concern
    left to its own audit task), so the invisible one here is the OLDER
    (lower-id) match, to land first in that iteration order."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    other_room = _room(3001)
    pc = make_pc(name="Worldseer", room_vnum=merc.ROOM_VNUM_SCHOOL)
    # A keyword no booted-world mob/player name collides with, so this
    # test's own pair is the only possible match.
    invisible = make_pc(name="Zqxcvinv", room_vnum=3001)  # older: lower id
    invisible.affected_by.set_bit(merc.AFF_INVISIBLE)
    visible = make_pc(name="Zqxcvvis", room_vnum=3001)  # newer: higher id
    try:
        found = pc.get_char_world("zqxcv")
        assert found is visible, found
        assert discord.drain() == []
    finally:
        for extra in (visible, invisible):
            if extra.instance_id in instance.characters:
                extra.extract(True)


def test_get_item_list_skips_an_invisible_newer_match(discord, booted_world):
    """handler.c get_obj_list (2087-2106): count only can_see_obj
    matches, in list order. The port built the full name-match list and
    can_see_item-checked only the index it picked, so an invisible newer
    sword (listed first, newest-first since Task 2) hid a visible older
    one -- and `0.sword` returned the LAST match instead of None."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Itemseer", room_vnum=merc.ROOM_VNUM_SCHOOL)
    visible = spawn_item(LONGSWORD, room)
    invisible = spawn_item(LONGSWORD, room)
    invisible.flags.invis = True

    found = pc.get_item_list("sword", room.items)
    assert found is visible, found

    assert pc.get_item_list("0.sword", room.items) is None
    assert discord.drain() == []


def test_get_item_world_skips_an_invisible_newer_match(discord, booted_world):
    """This port iterates instance.items by ascending instance id
    (oldest-first); the invisible one here is the OLDER (lower-id)
    match, to land first in that iteration order."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    other_room = _room(3001)
    pc = make_pc(name="Worlditemseer", room_vnum=merc.ROOM_VNUM_SCHOOL)
    # A keyword no booted-world item name collides with, so this test's
    # own pair is the only possible match.
    invisible = spawn_item(LONGSWORD, other_room)  # older: lower id
    invisible.name = "zqxcv sword"
    invisible.flags.invis = True
    visible = spawn_item(LONGSWORD, other_room)  # newer: higher id
    visible.name = "zqxcv sword"

    found = pc.get_item_world("zqxcv")

    assert found is visible, found
    assert discord.drain() == []


def test_spec_executioner_picks_the_first_criminal_in_room_order(
    discord, booted_world, monkeypatch
):
    """special.c spec_executioner: `{ crime = "KILLER"; break; }` and
    `{ crime = "THIEF"; break; }` each break on the FIRST match found
    walking the room, so a killer stops the scan before a later thief is
    ever checked. The port had no breaks, so the loop kept scanning and
    the LAST criminal in the room overwrote every earlier one."""
    from rom24 import fight, special

    room = _room(merc.ROOM_VNUM_SCHOOL)
    executioner = spawn_mob(3068, room)
    killer = make_pc(name="Firstcrim", room_vnum=merc.ROOM_VNUM_SCHOOL)  # older
    killer.act.set_bit(merc.PLR_KILLER)
    thief = make_pc(name="Secondcrim", room_vnum=merc.ROOM_VNUM_SCHOOL)  # newer
    thief.act.set_bit(merc.PLR_THIEF)
    # room.people is newest-first (Task 2): thief, then killer, then
    # executioner. Stock's break means the FIRST one found (thief) wins.

    hits = []
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dtype: hits.append(victim))

    result = special.spec_executioner(executioner)

    assert result is True
    assert hits == [thief], hits
    assert discord.drain() == []


def test_do_heal_uses_the_first_healer_in_room_order(discord, booted_world):
    """healer.c do_heal: `for (mob = ch->in_room->people; mob; mob = mob
    ->next_in_room) if (IS_NPC(mob) && IS_SET(mob->act, ACT_IS_HEALER))
    break;` -- the FIRST healer in room order (room.people is
    newest-first since Task 2, so this is the NEWER-arrived healer). The
    port had no break, so it kept the LAST healer (the older one)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Healpatient", room_vnum=merc.ROOM_VNUM_SCHOOL)
    older_healer = spawn_mob(3068, room)
    older_healer.act.set_bit(merc.ACT_IS_HEALER)
    older_healer.short_descr = "the old healer"
    newer_healer = spawn_mob(3068, room)  # arrives after: first in room.people
    newer_healer.act.set_bit(merc.ACT_IS_HEALER)
    newer_healer.short_descr = "the new healer"

    out = run(pc, "heal")

    assert newer_healer.short_descr in out.lower(), out
    assert older_healer.short_descr not in out.lower(), out
    assert discord.drain() == []


# --- Item 14 (new, found by the Task 2 review): a live exploit -- buy ---
# --- gave away every identical copy the keeper held, not just the ---
# --- number requested. ---

LANTERN = 3031  # a hooded brass lantern (worth > 0), from test_shop.py


def _stock_lanterns(keeper, n):
    """n fresh lanterns in keeper's inventory, under a keyword no real
    shop stock collides with."""
    made = []
    for _ in range(n):
        lantern = spawn_item(LANTERN, keeper)
        lantern.name = "zqxcv lantern"
        lantern.short_descr = "a zqxcv lantern"
        made.append(lantern)
    return made


def _matching(keeper):
    return [
        i
        for i in keeper.inventory
        if instance.items[i].vnum == LANTERN
        and instance.items[i].short_descr == "a zqxcv lantern"
    ]


def test_buy_one_takes_only_one(discord, booted_world):
    """act_obj.c do_buy: the hand-over loop is `for (count=0;
    count<number; count++)`, exactly `number` items -- separate from the
    earlier loop that only COUNTS how many match. The port's hand-over
    loop appended every matching item to `items` (not just `number` of
    them) and handed all of them over."""
    pc = make_pc(name="Buyone", room_vnum=3010)
    pc.gold, pc.silver = 1000, 0
    keeper = shop_utils.find_keeper(pc)
    _stock_lanterns(keeper, 4)
    obj = shop_utils.get_obj_keeper(pc, keeper, "zqxcv")
    cost = shop_utils.get_cost(keeper, obj, True)
    wealth_before = pc.gold * 100 + pc.silver

    out = run(pc, "buy zqxcv")

    assert "you buy" in out.lower(), out
    assert len(_matching(keeper)) == 3, "keeper should have exactly 3 left"
    wealth_after = pc.gold * 100 + pc.silver
    assert wealth_before - wealth_after == cost, "charge must be cost x 1"
    assert discord.drain() == []


def test_buy_n_star_item_takes_exactly_n(discord, booted_world):
    pc = make_pc(name="Buytwo", room_vnum=3010)
    pc.gold, pc.silver = 1000, 0
    keeper = shop_utils.find_keeper(pc)
    _stock_lanterns(keeper, 4)
    bought_before = sum(1 for i in pc.inventory if instance.items[i].vnum == LANTERN)
    obj = shop_utils.get_obj_keeper(pc, keeper, "zqxcv")
    cost = shop_utils.get_cost(keeper, obj, True)
    wealth_before = pc.gold * 100 + pc.silver

    out = run(pc, "buy 2*zqxcv")

    assert "you buy" in out.lower(), out
    bought_after = sum(1 for i in pc.inventory if instance.items[i].vnum == LANTERN)
    assert bought_after - bought_before == 2, out
    assert len(_matching(keeper)) == 2, "keeper should have exactly 2 left"
    wealth_after = pc.gold * 100 + pc.silver
    assert wealth_before - wealth_after == cost * 2, "charge must be cost x 2"
    assert discord.drain() == []


def test_buy_number_cap_rejects_out_of_range_multipliers(discord, booted_world):
    """act_obj.c do_buy: `if (number < 1 || number > 99) { act("$n tells
    you 'Get real!", ...); return; }`. 999* and 100* are too high; 0*
    and -3* parse to a number below 1 (game_utils.mult_argument returns
    0 for a non-digit prefix, which a leading '-' is). Every form must
    move nothing and take nothing."""
    for multiplier in ("999*", "100*", "0*", "-3*"):
        pc = make_pc(name="Buycapped", room_vnum=3010)
        pc.gold, pc.silver = 1000, 0
        keeper = shop_utils.find_keeper(pc)
        _stock_lanterns(keeper, 4)
        matching_before = len(_matching(keeper))
        wealth_before = pc.gold * 100 + pc.silver

        out = run(pc, "buy %szqxcv" % multiplier)

        assert "get real" in out.lower(), (multiplier, out)
        assert sum(1 for i in pc.inventory if instance.items[i].vnum == LANTERN) == 0, multiplier
        assert len(_matching(keeper)) == matching_before, (multiplier, "keeper's stock must be untouched")
        assert pc.gold * 100 + pc.silver == wealth_before, (multiplier, "no gold taken")
        pc.extract(True)
    assert discord.drain() == []


def test_buy_more_than_keeper_has_gives_nothing(discord, booted_world):
    pc = make_pc(name="Buygreedy", room_vnum=3010)
    pc.gold, pc.silver = 1000, 0
    keeper = shop_utils.find_keeper(pc)
    _stock_lanterns(keeper, 2)
    bought_before = sum(1 for i in pc.inventory if instance.items[i].vnum == LANTERN)

    out = run(pc, "buy 3*zqxcv")

    assert "don't have that many in stock" in out.lower(), out
    bought_after = sum(1 for i in pc.inventory if instance.items[i].vnum == LANTERN)
    assert bought_after == bought_before, "a failed buy must give nothing"
    assert len(_matching(keeper)) == 2, "keeper's stock must be untouched"
    assert discord.drain() == []


# --- Fix round 1, Critical item 1: multi_hit's own wait/daze countdown ---
# --- for a desc==NULL character, lost when item 4 (comm.c game_loop's ---
# --- descriptor walk) was fixed. ---


def test_multi_hit_decrements_an_npcs_wait_and_daze(discord, booted_world):
    """fight.c multi_hit (~191-196): `if (ch->desc == NULL) ch->wait =
    UMAX(0,ch->wait - PULSE_VIOLENCE);` (same for daze). comm.c
    game_loop's countdown only reaches a character with a descriptor; an
    NPC never has one, so without this line in multi_hit an NPC's
    wait/daze never counted down at all (the fix round 1 regression)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    mob = spawn_mob(3068, room)
    mob.position = merc.POS_DEAD  # multi_hit returns right after the
    # decrement, below the stunned check -- no combat setup needed.
    mob.wait = merc.PULSE_VIOLENCE + 5
    mob.daze = merc.PULSE_VIOLENCE + 3

    fight.multi_hit(mob, mob, merc.TYPE_UNDEFINED)

    assert mob.wait == 5
    assert mob.daze == 3
    assert discord.drain() == []


def test_multi_hit_decrements_a_link_dead_pcs_wait_and_daze(discord, booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Linkdeadwaiter", room_vnum=merc.ROOM_VNUM_SCHOOL)
    pc.desc = None  # link-dead
    pc.position = merc.POS_DEAD
    pc.wait = merc.PULSE_VIOLENCE + 2
    pc.daze = merc.PULSE_VIOLENCE + 1

    fight.multi_hit(pc, pc, merc.TYPE_UNDEFINED)

    assert pc.wait == 2
    assert pc.daze == 1
    assert discord.drain() == []


def test_multi_hit_leaves_a_connected_pcs_wait_and_daze_alone(discord, booted_world):
    """Fix round 2, item A.1: the `ch.desc is None` gate itself
    (fight.py ~131-134) had no test -- making the decrement
    unconditional still passed the whole suite. A PC with a descriptor
    (make_pc's stub desc, same as stock's d->character != NULL) must
    NOT be decremented here; comm.c game_loop's descriptor walk alone
    counts it down."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Deskedwaiter", room_vnum=merc.ROOM_VNUM_SCHOOL)
    assert pc.desc is not None  # make_pc's stub desc -- "connected"
    pc.position = merc.POS_DEAD  # multi_hit returns right after the
    # decrement, below the stunned check -- no combat setup needed.
    pc.wait = merc.PULSE_VIOLENCE + 2
    pc.daze = merc.PULSE_VIOLENCE + 1

    fight.multi_hit(pc, pc, merc.TYPE_UNDEFINED)

    assert pc.wait == merc.PULSE_VIOLENCE + 2, "a connected PC must not be decremented here"
    assert pc.daze == merc.PULSE_VIOLENCE + 1, "a connected PC must not be decremented here"
    assert discord.drain() == []


def test_multi_hit_gate_matters_over_a_real_violence_round(discord, booted_world, monkeypatch):
    """Fix round 2, item A.2 (stronger): a real TelnetClient PC in
    merc.descriptor_list, fighting an NPC, run through one real
    update_handler violence round (12 pulses; violence_update fires
    once, on the 12th). Each combatant must lose exactly
    PULSE_VIOLENCE: the PC through comm.c game_loop's descriptor walk
    (1 per pulse x 12 pulses), the NPC through multi_hit's own
    desc==None decrement (1 x PULSE_VIOLENCE, once per violence round).
    Removing the `ch.desc is None` gate makes multi_hit ALSO decrement
    the PC (it attacks the NPC too, inside the same violence_update
    call), dropping the PC's wait from 28 to 16 instead of 28.

    Wave 4 Task 1: the descriptor walk is in the input pass now (comm.c
    game_loop_unix 750-757), so the round is twelve comm.game_pulse()
    passes."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    room = _room(merc.ROOM_VNUM_SCHOOL)
    mob = spawn_mob(3068, room)
    pc = make_pc(name="Violencepc", room_vnum=merc.ROOM_VNUM_SCHOOL)
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.character = pc
    pc.desc = d
    d.set_connected(nanny.con_playing)
    pc.position = merc.POS_FIGHTING
    mob.position = merc.POS_FIGHTING
    pc.fighting = mob
    mob.fighting = pc
    pc.wait = pc.daze = mob.wait = mob.daze = 40

    monkeypatch.setattr(fight, "one_hit", lambda ch, v, dt: None)
    monkeypatch.setattr(fight, "check_assist", lambda ch, v: None)
    # Pin every pulse counter so these twelve passes fire nothing but the
    # descriptor countdown and one violence_update call (same pattern
    # as the item 4 / item 3-fix-round-1 tests).
    monkeypatch.setattr(update, "pulse_area", 999)
    monkeypatch.setattr(update, "pulse_npc", 999)
    monkeypatch.setattr(update, "pulse_violence", 12)
    monkeypatch.setattr(update, "pulse_point", 999)
    monkeypatch.setattr(update, "pulse_music", 999)
    monkeypatch.setattr(hotfix, "poll_files", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)

    for _ in range(12):
        comm.game_pulse()

    assert (pc.wait, pc.daze) == (28, 28), "descriptor walk only: 12 pulses x 1"
    assert (mob.wait, mob.daze) == (28, 28), "multi_hit only: one violence round x PULSE_VIOLENCE"
    assert discord.drain() == []
    pc.extract(True)


def test_multi_hit_wait_drop_lets_a_mob_bash_again(discord, booted_world, monkeypatch):
    """Without multi_hit's own decrement, a mob that just bashed (wait >
    0, no descriptor) could never reach 0 again through the
    descriptor-based game_loop countdown alone -- mob_hit's `if (ch->wait
    > 0) return;` bash gate (fight.py, same pulse) would stay shut
    forever. One case: wait drops to 0 in multi_hit, then mob_hit's own
    gate lets a forced bash roll through in the SAME call."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    mob = spawn_mob(3068, room)
    mob.off_flags.set_bit(merc.OFF_BASH)
    mob.position = merc.POS_FIGHTING
    mob.wait = merc.PULSE_VIOLENCE  # "just bashed" last round
    victim = make_pc(name="Bashtarget", room_vnum=merc.ROOM_VNUM_SCHOOL)
    victim.position = merc.POS_FIGHTING
    mob.fighting = victim
    victim.fighting = mob

    monkeypatch.setattr(fight, "one_hit", lambda ch, v, dt: None)
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: 0)
    # mob_hit's second and third attack rolls (fight.c 284, 296): the lowest roll
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    bashed = []
    monkeypatch.setattr(mob, "do_bash", lambda arg: bashed.append(arg))

    fight.multi_hit(mob, victim, merc.TYPE_UNDEFINED)

    assert mob.wait == 0, "multi_hit must decrement wait before mob_hit's gate"
    assert bashed == [""], "mob_hit's bash gate was still blocked"
    assert discord.drain() == []
