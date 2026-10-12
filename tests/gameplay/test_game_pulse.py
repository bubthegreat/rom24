"""Wave 4 Task 1: one stock game-loop pass per pulse (comm.game_pulse).

Stock comm.c game_loop_unix (659-850) makes one pass per pulse, four
pulses a second. One pass, in order:

- select, and new connections;
- the input pass: for each descriptor, `fcommand = FALSE`; read input
  (`timer = 0` if bytes came); `--daze` if > 0; `if (wait > 0) { --wait;
  continue; }`; then read_from_buffer reads ONE line, and the pager, the
  nanny or interpret runs it;
- update_handler();
- the output pass: process_output for each descriptor with a line read
  or output waiting;
- sleep to the next quarter second.

So WAIT_STATE(n) holds a player's next line for n pulses, and the line
runs in pulse n + 1. A player runs at most one line per pulse. The port
ran its input pass on every miniboa poll (about 5 per pulse) and counted
wait down in update_handler, after the input pass. A lagged line ran 1 to
2 pulses early, and typed-ahead lines ran 5 times faster than stock
(wave-4 backlog items 32 and 37).

Each pass here is `comm.game_pulse()`, as the real loop runs it. The
pulse counters are pinned so no area, mob, violence or tick update runs:
only the input pass, the descriptor countdown and the output pass.
"""
from types import SimpleNamespace

import pytest

from helpers import _room, make_pc, spawn_mob
from rom24 import comm, const, game_utils, hotfix, instance, merc, nanny, update
from rom24.miniboa.telnet import TelnetClient
from test_new_character_login import _FakeSock

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068
GA = "\xff\xf9"  # the IAC GA the port sends after a prompt (owner decision)


@pytest.fixture
def quiet_pulses(monkeypatch):
    """Pin every pulse counter, so update.pulse_once() fires no area, mob,
    violence, tick or music update in this test."""
    for counter in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, counter, 10**6)
    monkeypatch.setattr(hotfix, "poll_files", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)


@pytest.fixture
def connect(monkeypatch):
    """An empty descriptor list for one test, and a way to connect a pc to
    a real TelnetClient in CON_PLAYING, wired the way login wires it."""
    monkeypatch.setattr(merc, "descriptor_list", [])

    def _connect(pc):
        d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
        comm.init_descriptor(d)
        d.send_buffer = ""  # drop the greeting
        d.character = pc
        pc.desc = d
        pc.send = d.send
        d.set_connected(nanny.con_playing)
        pc.prompt = "<P> "
        pc.comm.set_bit(merc.COMM_PROMPT)
        pc.comm.rem_bit(merc.COMM_COMPACT)
        return d

    return _connect


def _queue(d, *lines):
    """Lines the client typed, waiting in miniboa's input queue."""
    d.command_list.extend(lines)
    d.cmd_ready = True


def _wire(d):
    """What reached d's socket since the last call, "\\r\\n" as "\\n"."""
    text = b"".join(d.sock.sent).decode("cp1252").replace("\r\n", "\n")
    d.sock.sent.clear()
    return text


def _gone(*things):
    for thing in things:
        if thing is not None and thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def test_lag_holds_for_wait_pulses_then_runs_the_next_pulse(
    booted_world, discord, connect, quiet_pulses, monkeypatch
):
    """bash in pass 0 sets wait to bash's beats (24). Each later input
    pass counts it down and skips the line, so kick runs in pass 25. kick
    sets wait to 12, so say runs in pass 25 + 12 + 1 = 38. The port ran
    kick in pass 24 and say in pass 36 (wave-4 backlog item 37).

    The bash roll is forced (do_bash reads game_utils.number_range(1,
    100); stock reads number_percent()), so the bash always lands (item
    38: the old test passed only by luck)."""
    real_range = game_utils.number_range
    monkeypatch.setattr(
        game_utils,
        "number_range",
        lambda a, b: 1 if (a, b) == (1, 100) else real_range(a, b),
    )
    room = _room(ROOM)
    pc = make_pc(name="Pulselag", room_vnum=ROOM, level=10)
    pc.learned["bash"] = 100
    pc.learned["kick"] = 100
    mob = spawn_mob(CITYGUARD, room, level=1)
    mob.hit = mob.max_hit = 10_000
    d = connect(pc)
    try:
        _queue(d, "bash cityguard", "kick", "say done")
        bash_beats = const.skill_table["bash"].beats
        kick_beats = const.skill_table["kick"].beats
        assert (bash_beats, kick_beats) == (24, 12)

        ran = {}
        out = ""
        for n in range(45):
            head = d.command_list[0] if d.command_list else None
            comm.game_pulse()
            out += _wire(d)
            if head is not None and (not d.command_list or d.command_list[0] != head):
                ran[head] = n

        assert "You slam into" in out
        assert "You say 'done'" in out
        assert ran == {
            "bash cityguard": 0,
            "kick": bash_beats + 1,
            "say done": bash_beats + 1 + kick_beats + 1,
        }
        assert ran == {"bash cityguard": 0, "kick": 25, "say done": 38}
        assert discord.drain() == []
    finally:
        _gone(mob, pc)


def test_one_line_per_player_per_pulse(booted_world, discord, connect, quiet_pulses):
    """Stock read_from_buffer reads one line per descriptor per pass. A
    second typed-ahead line waits, in order, for the next pulse."""
    pc = make_pc(name="Pulseone", room_vnum=ROOM)
    d = connect(pc)
    try:
        _queue(d, "say one", "say two")
        comm.game_pulse()
        out = _wire(d)
        assert "You say 'one'" in out
        assert "two" not in out
        assert d.command_list == ["say two"]

        comm.game_pulse()
        assert "You say 'two'" in _wire(d)
        assert d.command_list == []
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_thirty_players_each_typing_five_lines_finish_in_five_pulses(
    booted_world, discord, connect, quiet_pulses
):
    """Review Focus 2: thirty connections each paste five lines. Each
    pulse runs one line for every player, so all of them have run after
    five pulses. Every player sees its own lines echoed in order, one per
    pulse, and none is dropped."""
    letters = "abcdefghijklmnopqrstuvwxyz"
    pcs = [
        make_pc(name="Crowd" + letters[i % 26] + letters[i // 26], room_vnum=ROOM)
        for i in range(30)
    ]
    try:
        ds = [connect(pc) for pc in pcs]
        for d in ds:
            _queue(d, *("say %d" % n for n in range(1, 6)))
        seen = {d: "" for d in ds}
        for pulse in range(1, 6):
            comm.game_pulse()
            for d in ds:
                seen[d] += _wire(d)
                own = [n for n in range(1, 6) if "You say '%d'" % n in seen[d]]
                assert own == list(range(1, pulse + 1)), (d.character.name, pulse)
        for d in ds:
            assert d.command_list == []
            text = seen[d]
            spots = [text.index("You say '%d'" % n) for n in range(1, 6)]
            assert spots == sorted(spots)
        assert discord.drain() == []
    finally:
        _gone(*pcs)


def test_output_reaches_the_socket_in_the_same_pass(
    booted_world, discord, connect, quiet_pulses
):
    """Stock's output pass (process_output, comm.c 785-803) writes the
    pass's output and the prompt before the pass ends. Nothing is left in
    the send buffer, and nothing is left pending: a miniboa poll before
    the next pulse sends no second prompt."""
    pc = make_pc(name="Pulseout", room_vnum=ROOM)
    d = connect(pc)
    try:
        _queue(d, "say hi")
        comm.game_pulse()
        assert d.send_buffer == ""
        assert _wire(d) == "You say 'hi'\n\n<P> " + GA

        # What TelnetServer.poll() does for each client between pulses.
        if d.send_pending:
            d.socket_send()
        assert _wire(d) == ""

        # A pulse with no line and no output writes nothing.
        comm.game_pulse()
        assert _wire(d) == ""
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_daze_counts_down_in_the_input_pass(booted_world, discord, connect, quiet_pulses):
    """comm.c 750-751: `if (d->character != NULL && d->character->daze >
    0) --d->character->daze;`, in the input pass, before the wait check.
    So daze counts down in the same pass a wait holds the line, and
    update_handler (update.pulse_once) no longer counts either down."""
    pc = make_pc(name="Pulsedaze", room_vnum=ROOM)
    d = connect(pc)
    try:
        pc.daze, pc.wait = 3, 2
        _queue(d, "say held")

        update.pulse_once()
        assert (pc.daze, pc.wait) == (3, 2)

        comm.process_input()
        assert (pc.daze, pc.wait) == (2, 1)
        assert d.command_list == ["say held"]

        comm.game_pulse()
        assert (pc.daze, pc.wait) == (1, 0)
        assert d.command_list == ["say held"]  # the pass that took wait to 0 skips

        comm.game_pulse()
        assert (pc.daze, pc.wait) == (0, 0)
        assert d.command_list == []
        assert "You say 'held'" in _wire(d)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_game_loop_runs_one_pass_per_due_pulse(booted_world, monkeypatch):
    """The live loop polls the sockets on every pass, but runs the input
    pass, update_handler and the output pass (game_pulse) only when a
    pulse is due, one pulse at a time. The first pulse is due one pulse
    after the loop starts."""
    clock = iter([10_000, 10_100, 10_249, 10_300, 10_499, 10_500])
    polls = []
    pulses = []

    def poll():
        polls.append(True)
        if len(polls) == 6:
            monkeypatch.setattr(comm, "done", True)

    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm.db, "boot_db", lambda: None)
    monkeypatch.setattr(comm.instance, "save", lambda: None)
    monkeypatch.setattr(comm.lifecycle, "on_boot", lambda *a, **k: None)
    monkeypatch.setattr(comm.lifecycle, "on_shutdown", lambda *a, **k: None)
    monkeypatch.setattr(update, "previous_pulse", -1)
    monkeypatch.setattr(update, "get_precise_time", lambda: next(clock))
    monkeypatch.setattr(comm, "game_pulse", lambda: pulses.append(len(polls)))
    monkeypatch.setattr(comm, "process_input", lambda: pytest.fail("input outside a pulse"))
    monkeypatch.setattr(update, "update_handler", lambda: pytest.fail("update outside a pulse"))

    comm.game_loop(SimpleNamespace(port=4000, poll=poll))

    assert len(polls) == 6
    assert pulses == [3, 5]  # 9_999 + 250 = 10_249, then 10_499
    assert update.previous_pulse == 10_499
