"""Wave 2 Task 9 fix round 2: a brand-new character's first login.

Stock comm.c CON_READ_MOTD places the character with ONE chain:
`if (ch->level == 0) {... school ...} else if (ch->in_room != NULL) {...}
else if (IS_IMMORTAL(ch)) {... chat ...} else {... temple ...}`.

The port's level-0 block raised the level to 1 and put the character in the
school, and then a separate `if ... not ch.level == 0` put it in that same
room a second time. Room.put raised ValueError, so every new player's login
stopped right after the newbie help: no look, no wiznet, no unread.
"""
import os

from rom24 import comm, instance, merc, nanny, settings
from rom24.miniboa.telnet import TelnetClient


class _FakeSock:
    """Just enough of a socket for TelnetClient: captures what gets sent."""

    def __init__(self):
        self.sent = []

    def fileno(self):
        return 1

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


def _type(d, line):
    """One input line through the game loop's input pass, then one output
    pass. Returns what reached the socket."""
    start = len(d.sock.sent)
    d.command_list.append(line)
    d.cmd_ready = True
    comm.process_input()
    d.socket_send()
    return b"".join(d.sock.sent[start:]).decode("cp1252").replace("\r\n", "\n")


def test_brand_new_character_enters_the_school_room_once(booted_world, monkeypatch, discord):
    monkeypatch.setattr(merc, "descriptor_list", [])
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    school = instance.rooms[instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0]]
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    try:
        out = ""
        # con_get_name, con_confirm_new_name, con_get_new_password,
        # con_confirm_new_password, con_get_new_race, con_get_new_sex,
        # con_get_new_class, con_get_alignment, con_default_choice,
        # con_pick_weapon, and a Return for con_read_motd.
        for line in (
            "Freshling", "y", "secret1", "secret1", "human", "m", "warrior",
            "n", "n", "sword", "",
        ):
            out += _type(d, line)

        assert discord.drain() == []
        ch = d.character
        assert d.is_connected(nanny.con_playing)
        assert ch.level == 1
        assert ch.in_room is school
        assert school.inventory.count(ch.instance_id) == 1
        assert "Ah! Another mortal, seeking adventure." in out  # newbie info
        assert school.name in out  # the auto look after placement
    finally:
        # Remove every Pc this login registered under the name. con_get_name
        # builds one (save.legacy_load_char_obj) and con_confirm_new_password
        # builds a second; the first is never unregistered (reported as a
        # separate bug). Leaving either behind breaks later tests that walk
        # instance.players (e.g. weather_update).
        for pc in [p for p in instance.players.values() if p.name == "Freshling"]:
            if pc.in_room is not None:
                pc.extract(True)
            elif pc.instance_id in instance.characters:
                pc.instance_destructor()
