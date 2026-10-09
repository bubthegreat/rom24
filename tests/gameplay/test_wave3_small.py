"""Wave 3, Task 3: small stock divergences (backlog items 6-14).

Each test cites the stock function it protects. Stock source lives under
.superpowers/ref/rom24b6/src/.
"""
from types import MethodType

from rom24 import comm, const, handler_magic, instance, merc, nanny, update

from helpers import make_pc, run, spawn_mob, _room
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _create_and_quit,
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
    """comm.c check_reconnect walks char_list, which stock's char_to_room
    builds newest-first (new characters are linked at the head). Two
    link-dead Pcs sharing a name: stock's reconnect finds the newer one
    first. The port walked instance.players in insertion (oldest-first)
    order."""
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
    decremented until after it logged all the way in."""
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
        monkeypatch.setattr(update, "get_precise_time", lambda: 10_000)
        monkeypatch.setattr(
            update, "previous_pulse", 10_000 - merc.MILLISECONDS_PER_PULSE
        )

        update.update_handler()

        assert ch.wait == 4
        assert discord.drain() == []
    finally:
        _type(d2, "")  # finish login so teardown can find/extract ch normally
        _gone(d2.character)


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


def test_process_descriptor_resets_switched_mobs_timer(discord, booted_world):
    """comm.c game_loop resets d->character->timer = 0 (lines ~550, 738),
    not CH(d) (d->original while switched). The port used handler_ch.CH(d),
    so a switched immortal typing kept resetting the ORIGINAL's timer
    instead of the controlled mob's -- the mob it is actually puppeting
    could still idle out."""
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

    comm._process_descriptor(d)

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
    assert pc.prompt == "ALL"
