"""Error boundaries in the live loop: one failure must not hurt anyone else."""
from types import MethodType

import pytest

from helpers import make_pc, run
from rom24 import api, boundary, comm, handler_pc, instance, interp, living, merc, nanny, special

pytestmark = pytest.mark.usefixtures("booted_world")


class _LiveDesc:
    """Descriptor stand-in that process_input can drive: one queued input line."""

    def __init__(self, ch, line, state=nanny.con_playing):
        self.active = True
        self.command_list = [line]
        self.cmd_ready = True
        self.character = ch
        self.original = None
        self.snoop_by = None
        self.sent = []
        self.connected = MethodType(state, self)

    def is_connected(self, state):
        return self.connected == MethodType(state, self)

    def get_command(self):
        cmd = self.command_list.pop(0) if self.command_list else None
        self.cmd_ready = bool(self.command_list)
        return cmd

    def send(self, text):
        self.sent.append(text)


@pytest.fixture
def temp_commands(booted_world):
    """Register xboomx (raises) and xpingx (answers pong); remove them afterwards."""

    def do_xboomx(ctx):
        raise RuntimeError("boom")

    def do_xpingx(ctx):
        ctx.ch.send("pong")

    api.register("xboomx", do_xboomx, pos=merc.POS_DEAD)
    api.register("xpingx", do_xpingx, pos=merc.POS_DEAD)
    yield
    for name in ("xboomx", "xpingx"):
        interp.cmd_table.pop(name, None)
        if hasattr(living.Living, "do_" + name):
            delattr(living.Living, "do_" + name)


def test_raising_command_apologizes_reports_and_spares_other_players(
    temp_commands, discord, monkeypatch
):
    boomer = make_pc(name="Boomer")
    pinger = make_pc(name="Pinger")
    d1 = _LiveDesc(boomer, "xboomx now")
    d2 = _LiveDesc(pinger, "xpingx")
    monkeypatch.setattr(merc, "descriptor_list", [d1, d2])

    comm.process_input()

    assert d1.sent == [comm.APOLOGY]
    assert "pong" in "".join(pinger.captured)
    [post] = discord.drain()
    assert "RuntimeError: boom" in post
    assert "player=Boomer" in post
    assert "cmd=xboomx now" in post
    assert "room=%d" % merc.ROOM_VNUM_SCHOOL in post
    assert "subsystem=command" in post


def test_login_input_is_never_posted(discord, monkeypatch, booted_world):
    def con_boom(self):
        self.get_command()
        raise RuntimeError("login broke")

    d = _LiveDesc(make_pc(name="Newbie"), "hunter2", state=con_boom)
    monkeypatch.setattr(merc, "descriptor_list", [d])

    comm.process_input()

    assert d.sent == [comm.APOLOGY]
    [post] = discord.drain()
    assert "hunter2" not in post
    assert "cmd=" + comm.LOGIN_REDACTED in post
    assert "player=" not in post


def test_check_breaker_halts_with_reason(monkeypatch):
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    for _ in range(boundary.HALT_ERRORS + 1):
        boundary.breaker.record()

    comm.check_breaker()

    assert comm.done is True
    assert comm.shutdown_reason.startswith("halt: more than 50 errors")


def test_check_breaker_does_nothing_when_healthy(monkeypatch):
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    comm.check_breaker()
    assert comm.done is False
    assert comm.shutdown_reason is None


from helpers import spawn_mob, _room
from rom24 import fight, instance, update
from rom24.flags import ActFlag, CommFlag


@pytest.fixture
def one_pulse(monkeypatch):
    """Arrange for update_handler to run exactly one pulse with npc + violence due."""
    monkeypatch.setattr(update, "previous_pulse", update.get_precise_time() - merc.MILLISECONDS_PER_PULSE - 1)
    monkeypatch.setattr(update, "pulse_area", 999)
    monkeypatch.setattr(update, "pulse_npc", 1)
    monkeypatch.setattr(update, "pulse_violence", 1)
    monkeypatch.setattr(update, "pulse_point", 999)
    monkeypatch.setattr(update, "aggr_update", lambda: None)


def test_failing_subsystem_does_not_stop_the_next(one_pulse, discord, monkeypatch):
    calls = []

    def broken_npc_update():
        raise RuntimeError("npc tick broke")

    monkeypatch.setattr(update, "npc_update", broken_npc_update)
    monkeypatch.setattr(fight, "violence_update", lambda: calls.append("violence"))

    update.update_handler()

    assert calls == ["violence"]
    [post] = discord.drain()
    assert "RuntimeError: npc tick broke" in post
    assert "subsystem=npc_update" in post


def test_raising_spec_fun_does_not_stop_other_mobs(booted_world, discord, monkeypatch):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    broken = spawn_mob(3068, room)
    healthy = spawn_mob(3068, room)
    ran = []

    def spec_boom(mob):
        raise RuntimeError("spec_fun broke")

    def spec_ok(mob):
        ran.append(mob)
        return True  # "handled": npc_update skips the rest of this mob's tick

    for mob, fn in ((broken, spec_boom), (healthy, spec_ok)):
        monkeypatch.setitem(special.spec_table, fn.__name__, fn)
        mob.spec_fun = fn.__name__
        mob.act |= ActFlag.UPDATE_ALWAYS
    # Only these two mobs tick, in this order: broken first.
    monkeypatch.setattr(
        instance, "characters", {broken.instance_id: broken, healthy.instance_id: healthy}
    )

    update.npc_update()

    assert ran == [healthy]
    [post] = discord.drain()
    assert "subsystem=npc_update" in post
    assert "entity=" in post


def test_one_player_spamming_a_failing_command_does_not_halt(temp_commands, monkeypatch):
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    d = _LiveDesc(make_pc(name="Spammer"), "unused")
    # Distinct string objects, as the socket produces them (see F3's identity check).
    d.command_list = ["xboomx %d" % i for i in range(60)]
    monkeypatch.setattr(merc, "descriptor_list", [d])

    for _ in range(60):
        comm.process_input()

    assert d.sent == [comm.APOLOGY] * 60
    assert boundary.breaker.tripped is False
    comm.check_breaker()
    assert comm.done is False


def test_one_spec_fun_shared_by_many_mobs_does_not_halt(booted_world, monkeypatch):
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    room = _room(merc.ROOM_VNUM_SCHOOL)
    mobs = [spawn_mob(3068, room) for _ in range(21)]
    failures = []

    def spec_boom(mob):
        failures.append(mob)
        raise RuntimeError("shared spec_fun broke")

    monkeypatch.setitem(special.spec_table, "spec_boom", spec_boom)
    for mob in mobs:
        mob.spec_fun = "spec_boom"
        mob.act |= ActFlag.UPDATE_ALWAYS
    monkeypatch.setattr(instance, "characters", {mob.instance_id: mob for mob in mobs})

    for _ in range(3):
        update.npc_update()

    assert len(failures) == 63  # more than HALT_ERRORS, all contained per mob
    assert boundary.breaker.tripped is False
    comm.check_breaker()
    assert comm.done is False


def test_prompt_failure_still_sends_output(discord, monkeypatch):
    ch = make_pc(name="Prompty")
    d = _LiveDesc(ch, "unused")
    d.send_buffer = "You see a fountain.\n"
    flushed = []
    d.miniboa_send = lambda: flushed.append(True)

    def broken_prompt(ch):
        raise RuntimeError("prompt broke")

    monkeypatch.setattr(comm, "bust_a_prompt", broken_prompt)

    comm.process_output(d)

    assert flushed == [True]
    [post] = discord.drain()
    assert "RuntimeError: prompt broke" in post
    assert "subsystem=output" in post
    assert "player=Prompty" in post
    assert boundary.breaker.tripped is False and len(boundary.breaker._times) == 0


def test_failed_line_that_was_never_consumed_is_dropped(discord, monkeypatch, booted_world):
    # Like con_read_motd: the state raises before it calls get_command().
    def con_stuck(self):
        raise RuntimeError("motd broke")

    d = _LiveDesc(make_pc(name="Stuck"), "first", state=con_stuck)
    d.command_list.append("second")
    monkeypatch.setattr(merc, "descriptor_list", [d])

    comm.process_input()
    assert d.command_list == ["second"]
    assert d.cmd_ready is True

    comm.process_input()
    assert d.command_list == []
    assert d.cmd_ready is False

    comm.process_input()  # nothing left: the line is not retried forever
    assert d.sent == [comm.APOLOGY, comm.APOLOGY]


@pytest.fixture
def secret_command(booted_world):
    """Register xsecretx: never logged (like `password`), and it raises."""

    def do_xsecretx(ctx):
        raise RuntimeError("secret broke")

    api.register("xsecretx", do_xsecretx, pos=merc.POS_DEAD, log=merc.LOG_NEVER)
    yield
    interp.cmd_table.pop("xsecretx", None)
    if hasattr(living.Living, "do_xsecretx"):
        delattr(living.Living, "do_xsecretx")


def test_never_logged_command_has_its_arguments_redacted(secret_command, discord, monkeypatch):
    d = _LiveDesc(make_pc(name="Secretive"), "xsecretx hunter2")
    monkeypatch.setattr(merc, "descriptor_list", [d])

    comm.process_input()

    assert d.sent == [comm.APOLOGY]
    [post] = discord.drain()
    assert "xsecretx" in post
    assert "hunter2" not in post
    assert "cmd=xsecretx " + comm.ARGS_REDACTED in post


def test_alias_to_never_logged_command_is_redacted(secret_command, discord, monkeypatch):
    ch = make_pc(name="Aliaser")
    ch.alias = {"qqq": "xsecretx"}
    d = _LiveDesc(ch, "qqq hunter2")
    monkeypatch.setattr(merc, "descriptor_list", [d])

    comm.process_input()

    assert d.sent == [comm.APOLOGY]
    [post] = discord.drain()
    assert "hunter2" not in post
    assert "cmd=qqq " + comm.ARGS_REDACTED in post


def test_redaction_failure_redacts_and_still_runs_commands(temp_commands, discord, monkeypatch):
    def broken(ch, line):
        raise RuntimeError("resolver broke")

    monkeypatch.setattr(comm, "_command_log_level", broken)
    boomer = make_pc(name="Boomer")
    pinger = make_pc(name="Pinger")
    d1 = _LiveDesc(boomer, "xboomx xyzzy")
    d2 = _LiveDesc(pinger, "xpingx")
    monkeypatch.setattr(merc, "descriptor_list", [d1, d2])

    comm.process_input()

    assert d1.sent == [comm.APOLOGY]
    assert "pong" in "".join(pinger.captured)
    [post] = discord.drain()
    assert "xyzzy" not in post
    assert "cmd=xboomx " + comm.ARGS_REDACTED in post


def test_context_lookup_failure_still_runs_the_command(temp_commands, discord, monkeypatch):
    from rom24 import handler_ch

    boomer = make_pc(name="Boomer")
    pinger = make_pc(name="Pinger")
    d1 = _LiveDesc(boomer, "xboomx now")
    d2 = _LiveDesc(pinger, "xpingx")
    monkeypatch.setattr(merc, "descriptor_list", [d1, d2])
    real_ch = handler_ch.CH
    broke = []

    def ch_breaks_once(d):
        if not broke:  # only the first call: the context lookup for d1
            broke.append(d)
            raise RuntimeError("CH broke")
        return real_ch(d)

    monkeypatch.setattr(handler_ch, "CH", ch_breaks_once)

    comm.process_input()

    assert broke == [d1]
    assert d1.sent == [comm.APOLOGY]  # the command still ran (and raised)
    assert "pong" in "".join(pinger.captured)
    [post] = discord.drain()
    assert "RuntimeError: boom" in post
    assert "player=" not in post and "room=" not in post
    assert "cmd=xboomx " + comm.ARGS_REDACTED in post  # no character: no alias check


def test_failed_line_that_was_consumed_keeps_an_identical_next_line(discord, monkeypatch, booted_world):
    # CPython shares one object per one-character string, so the head-identity
    # check alone would also drop the second "n".
    def con_consume_then_raise(self):
        self.get_command()
        raise RuntimeError("move broke")

    d = _LiveDesc(make_pc(name="Walker"), "n", state=con_consume_then_raise)
    d.command_list.append("n")
    assert d.command_list[0] is d.command_list[1]
    monkeypatch.setattr(merc, "descriptor_list", [d])

    comm.process_input()

    assert d.command_list == ["n"]
    assert d.cmd_ready is True
    assert d.sent == [comm.APOLOGY]


def test_wound_message_does_not_re_roll_can_see(discord, monkeypatch, booted_world):
    """Task 10 carry-in 12: stock comm.c process_output names the wound
    message's subject with a plain ternary, IS_NPC(victim) ? short_descr :
    name (comm.c ~1235), after already gating the whole block on
    can_see(ch,victim). The port instead called state_checks.PERS(victim,
    body), which runs can_see(victim) a SECOND time. can_see's sneak/hide
    branches roll randomly, so the second call can disagree with the first
    and show "someone" even though the gate already confirmed the body can
    see the victim."""
    body = make_pc(name="Woundwatcher", level=20)
    victim = make_pc(name="Woundtarget", level=20, room_vnum=body.in_room.vnum)
    body.fighting = victim
    victim.hit = victim.max_hit = 100  # deterministic wound text
    body.comm &= ~CommFlag.PROMPT  # skip bust_a_prompt; irrelevant here

    calls = {"n": 0}

    def flaky_can_see(self, other):
        calls["n"] += 1
        return calls["n"] == 1  # only the first (gate) call says yes

    monkeypatch.setattr(living.Living, "can_see", flaky_can_see)

    d = _LiveDesc(body, "unused")
    d.send_buffer = "x"
    d.miniboa_send = lambda: None

    comm.process_output(d)

    assert discord.drain() == []
    out = "".join(body.captured)
    assert "someone" not in out.lower(), (
        "wound message re-ran can_see and fell back to 'someone': %r" % out
    )
    assert "woundtarget" in out.lower(), out


@pytest.mark.parametrize("command", ["shutdown", "reboot", None])
def test_one_failed_save_stops_no_other_at_the_end(booted_world, discord, monkeypatch, command):
    """do_shutdown, do_reboot and instance.save save every player. A wrong
    value in one of them raises; the rest must still be saved."""
    first, second = make_pc(name="Lastone", level=merc.MAX_LEVEL), make_pc(name="Lasttwo", level=10)
    first.gold, second.gold = "lots", 77
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", "")
    closed = []
    monkeypatch.setattr(comm, "close_socket", closed.append)
    monkeypatch.setattr(merc, "descriptor_list", [first.desc, second.desc])
    try:
        if command:
            run(first, command)
            assert closed == [first.desc, second.desc]
        else:
            instance.save()
        assert handler_pc.Pc.load_stub("Lasttwo") is not None
        assert handler_pc.Pc.load_stub("Lastone") is None
        assert any("gold" in post for post in discord.drain())
    finally:
        first.gold = 0
        first.extract(True)
        second.extract(True)
