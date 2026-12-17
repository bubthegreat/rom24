"""The output-limits sweep (tools/difftest/scenarios/output_caps.py),
parity wave 6, Task 1d.

Pure Python: a recording session stands in for the two servers. These
tests pin that each section still sends its key command (mwhere, look in,
replay, the stuck reader), and the arithmetic each section rests on: each
list passes stock's 16384-character BUFFER (recycle.c add_buf 589-615),
and the stuck reader's two texts make exactly 31999 characters, one under
stock's 32000-byte close (comm.c write_to_buffer 1485). The last tests
drive the harness pieces the sweep added (a stuck reader, s.logs) over
loopback sockets, with no server."""

import pathlib
import re
import socket
import time

import pytest

from tools.difftest import allowlist, normalize, report, scenario
from tools.difftest.client import Client
from tools.difftest.scenario import ScenarioError
from tools.difftest.scenarios import output_caps

OC = output_caps
PROMPT = "\n<<1000>> "  # the "\n\r" process_output writes, then the sentinel prompt


class _Step:
    def __init__(self, outputs=None):
        self.outputs = outputs or {}
        self.note = ""


class Recorder:
    """Records the calls. ``stock(kind, who, line, n)`` gives, for one
    step, {player: the normalized text stock seems to send}, or None; ``n``
    counts the earlier calls with the same (kind, who, line)."""

    def __init__(self, stock=None):
        self.calls = []
        self.seen = {}
        self.players = {}
        self.stock = stock or (lambda kind, who, line, n: None)

    def _step(self, kind, who, line):
        key = (kind, who, line)
        n = self.seen.get(key, 0)
        self.seen[key] = n + 1
        texts = self.stock(kind, who, line, n)
        return _Step({player: {"stock": text} for player, text in texts.items()} if texts else None)

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=(), player=None, until=None, imp=False, rcvbuf=None):
        self.calls.append(("login", name, rcvbuf))

    def cmd(self, who, line, label=None):
        self.calls.append(("cmd", who, line, label))
        return self._step("cmd", who, line)

    def wait_out(self, who):
        self.calls.append(("wait", who))
        return self._step("wait", who, "")

    def send(self, who, line, passes=1):
        self.calls.append(("send", who, line))
        return self._step("send", who, line)

    def drop(self, who):
        self.calls.append(("drop", who))

    def stall(self, who):
        self.calls.append(("stall", who))

    def unstall(self, who):
        self.calls.append(("unstall", who))

    def logs(self, *patterns):
        self.calls.append(("logs",) + patterns)

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))


def _as_normalized(stock_text):
    """Stock's "\\n\\r" line ends as the harness shows them (normalize)."""
    return normalize.fix_newlines(stock_text)


def _stock(close_after=45, mwhere=None, box=None):
    """Stock text by step: the stuck reader's two checked commands (their
    real text unless given), and Witness's "lost link" line on the
    ``close_after``-th send of the stall loop (None: never)."""
    mwhere = OC.mwhere_text() if mwhere is None else mwhere
    box = OC.box_text() if box is None else box

    def stock(kind, who, line, n):
        if (kind, who, line) == ("cmd", OC.STUCK, OC.MWHERE):
            return {OC.STUCK: _as_normalized(mwhere) + PROMPT}
        if (kind, who, line) == ("cmd", OC.STUCK, OC.LOOK_BOX):
            return {OC.STUCK: _as_normalized(box) + PROMPT}
        if kind == "send" and who == OC.STUCK and close_after is not None:
            sends = n * 2 + (1 if line == OC.LOOK_BOX else 0) + 1  # the loop alternates, mwhere first
            if sends == close_after:
                return {OC.WATCHER: OC.LOST_LINK + "\n", OC.AFKER: OC.LOST_LINK + "\n"}
        return None

    return stock


def _record(stock=None):
    rec = Recorder(stock or _stock())
    OC.steps(rec)
    return rec


def _commands(calls):
    return [(call[1], call[2]) for call in calls if call[0] in ("cmd", "send")]


# -- the sections and their seeds ---------------------------------------------


def test_each_section_seeds_first_and_checks_the_rng_last():
    calls = _record().calls
    seeds = [i for i, call in enumerate(calls) if call[0] == "seed"]
    assert [calls[i][1] for i in seeds] == [OC.SEED + n for n in range(len(seeds))]
    assert len(seeds) == 7  # set-up, mwhere, look in, replay, paged replay, box, stuck reader
    assert calls[:2] == [("make_imp", OC.IMP), ("seed", OC.SEED)]  # seeded right after the imp's login
    for i in seeds[1:]:
        assert calls[i - 1] == ("rng",), calls[i - 3 : i + 1]
    assert calls[-1] == ("rng",)


def test_every_move_is_waited_out():
    """Global Constraints, "Sweep scenarios wait out lag": act_move.c
    move_char 188 sets WAIT_STATE(ch, 1)."""
    calls = _record().calls
    moves = [i for i, call in enumerate(calls) if call[0] == "cmd" and call[2] == "north"]
    assert len(moves) == 3
    for i in moves:
        assert calls[i + 1] == ("wait", calls[i][1])


# -- Section A: the 16384-character cut -----------------------------------------


def _section(calls, n):
    """The calls from section n's seed up to the next seed."""
    seeds = [i for i, call in enumerate(calls) if call[0] == "seed"]
    end = seeds[n + 1] if n + 1 < len(seeds) else len(calls)
    return calls[seeds[n] : end]


def test_mwhere_lists_more_conans_than_the_buffer_holds_at_scroll_0():
    calls = _record().calls
    setup, part = _section(calls, 0), _section(calls, 1)
    assert ("cmd", OC.IMP, "scroll 0", None) in setup
    loads = [call for call in part if call[:3] == ("cmd", OC.IMP, "load mob %d" % OC.CONAN)]
    assert len(loads) == OC.CONANS
    lines = [OC.mwhere_line(n) for n in range(1, OC.CONANS + 1)]
    kept = OC.buffer_cut(lines)
    assert len(kept) == 221 * 74 == 16354  # 221 of 225 lines: the 222nd is the first dropped
    assert sum(map(len, lines)) > OC.BUF_LIMIT
    at = part.index(("cmd", OC.IMP, OC.MWHERE, None))
    assert part[at + 1][:2] == ("cmd", OC.IMP) and part[at + 1][2].startswith("say ")  # the link is still open
    assert ("logs", OC.OVERFLOW_LOG) in part[at:]


def test_look_in_cuts_inside_a_line_with_combine_off():
    """show_list_to_char adds each object's text, then "\\n\\r" (combine
    off: act_info.c 205-219). 127 lines of 128 fit, the 128th text fits,
    and its "\\n\\r" is the first piece dropped."""
    part = _section(_record().calls, 2)
    commands = _commands(part)
    assert (OC.IMP, "string obj %s short %s" % (OC.CUT_NAME, OC.CUT_SHORT)) in commands
    clones = commands.count((OC.IMP, "clone obj %s" % OC.CUT_NAME))
    assert clones + 1 == OC.CUT_OBJECTS
    at = commands.index((OC.IMP, OC.LOOK_BAG))
    assert commands.index((OC.IMP, "combine")) < at
    assert commands.index((OC.IMP, "put all.%s bag" % OC.CUT_NAME)) < at
    assert commands[at + 1][1].startswith("say ")
    pieces = [OC.CUT_SHORT, "\n\r"] * OC.CUT_OBJECTS
    kept = OC.buffer_cut(pieces)
    assert kept.endswith("\n\r" + OC.CUT_SHORT)  # no line end after the last text
    assert len(kept) == 127 * 128 + 126 == 16382
    assert OC.bag_text() == "A bag holds:\n\r" + kept
    assert ("logs", OC.OVERFLOW_LOG) in part


@pytest.mark.parametrize("section, scroll", [(3, "scroll 0"), (4, "scroll 24")])
def test_replay_gets_more_tells_than_the_buffer_holds(section, scroll):
    """do_tell (act_comm.c 876-890): a tell to an AFK player goes into pcdata->buffer.
    65 tells of 252 characters fit; the 66th is the first dropped."""
    part = _section(_record().calls, section)
    commands = _commands(part)
    assert commands[0] == (OC.AFKER, scroll)
    afk = [i for i, command in enumerate(commands) if command == (OC.AFKER, "afk")]
    assert len(afk) == 2
    tells = commands[afk[0] + 1 : afk[1]]
    assert tells == [(OC.WATCHER, "tell afker %s" % OC.tell_text(n)) for n in range(1, OC.TELLS + 1)]
    assert all(len("tell afker %s" % OC.tell_text(n)) < 254 for n in range(1, OC.TELLS + 1))  # stock's line limit
    assert commands[afk[1] + 1] == (OC.AFKER, OC.REPLAY)
    kept = OC.buffer_cut([OC.tell_line(n) for n in range(1, OC.TELLS + 1)])
    assert kept == "".join(OC.tell_line(n) for n in range(1, 66))
    assert ("logs", OC.OVERFLOW_LOG) in part


def test_the_paged_replay_walks_its_pages():
    """`scroll 24` gives a new character's 22 lines (do_scroll keeps lines
    - 2, act_info.c 582): 65 lines are three pages on both servers."""
    assert OC.SCROLL_NORMAL - 2 == OC.PAGELEN == 22
    part = _section(_record().calls, 4)
    labels = [call[3] for call in part if call[0] == "cmd" and call[1] == OC.AFKER and call[2] == ""]
    assert labels == ["Afker: (empty line, page 2)", "Afker: (empty line, page 3)"]


def test_the_scroll_0_replay_is_cleared_after_it_is_shown():
    commands = _commands(_section(_record().calls, 3))
    assert commands.count((OC.AFKER, OC.REPLAY)) == 2  # do_replay 265: clear_buf


def test_the_paged_replay_allows_quote_the_lines_of_its_pages():
    """The even-pages Allows name the 23rd and 44th tells: stock's page 2
    starts with a lone \\r before the 23rd, and the port's page 2 holds the
    44th, which starts stock's page 3."""
    page2, page3 = "Afker: (empty line, page 2)", "Afker: (empty line, page 3)"
    line23, line44 = (OC.tell_line(n)[:-2] for n in (23, 44))
    cases = [
        (page2, normalize.Hunk("changed", [line23], ["\r" + line23])),
        (page2, normalize.Hunk("port only", [line44], [])),
        (page3, normalize.Hunk("stock only", [], [line44])),
    ]
    for step, hunk in cases:
        assert allowlist.find("output_caps", hunk, step=step) is not None, (step, hunk.kind)
        assert allowlist.find("output_caps", hunk, step="Afker: replay") is None
        assert allowlist.find("communication", hunk, step=step) is None
    other = OC.tell_line(24)[:-2]
    assert allowlist.find("output_caps", normalize.Hunk("port only", [other], []), step=page2) is None


# -- Section B: the 32000-byte close ----------------------------------------------


def test_the_two_stuck_texts_make_one_under_the_close():
    assert len(OC.mwhere_text()) == 16354
    assert len(OC.box_text()) == len("A box holds:\n\r") + OC.BOX_OBJECTS * (len(OC.BOX_SHORT) + 2) == 15645
    assert len(OC.mwhere_text()) + len(OC.box_text()) == OC.OUTPUT_CAP - 1
    assert OC.buffer_cut([OC.BOX_SHORT, "\n\r"] * OC.BOX_OBJECTS) == "".join([OC.BOX_SHORT, "\n\r"] * OC.BOX_OBJECTS)


def test_the_stuck_reader_is_set_up_reading_then_stalled():
    calls = _record().calls
    box, stuck = _section(calls, 5), _section(calls, 6)
    commands = _commands(box)
    assert commands[:2] == [(OC.STUCK, "scroll 0"), (OC.STUCK, "combine")]  # one line an object, as in the bag
    assert (OC.STUCK, "drop box") in commands
    checked = [line for who, line in commands if who == OC.STUCK and line in (OC.MWHERE, OC.LOOK_BOX)]
    assert checked == [OC.MWHERE, OC.LOOK_BOX]
    assert commands[-1] == (OC.STUCK, "quit")
    assert stuck[1] == ("login", OC.STUCK, OC.STALL_RCVBUF)
    assert stuck[2] == ("stall", OC.STUCK)


def test_the_stuck_reader_alternates_its_commands_until_stock_closes():
    calls = _record(_stock(close_after=45)).calls
    stuck = _section(calls, 6)
    sends = [call for call in stuck if call[0] == "send"]
    assert [call[2] for call in sends] == [OC.MWHERE, OC.LOOK_BOX] * 22 + [OC.MWHERE]
    at = max(i for i, call in enumerate(stuck) if call[0] == "send")
    assert stuck[at + 1] == ("unstall", OC.STUCK)
    assert stuck[at + 2] == ("logs", OC.CLOSE_LOG)
    assert ("cmd", OC.WATCHER, "look", None) in stuck[at:]
    assert ("login", OC.STUCK, None) in stuck[at:]  # Reconnecting.


def test_the_stall_loop_raises_when_stock_never_closes():
    with pytest.raises(ScenarioError, match="lost his link"):
        _record(_stock(close_after=None))


@pytest.mark.parametrize("which", ["mwhere", "box"])
def test_a_stuck_text_of_another_length_stops_the_scenario(which):
    texts = {"mwhere": OC.mwhere_text()[:-74], "box": OC.box_text() + "x\n\r"}
    with pytest.raises(ScenarioError, match="characters"):
        _record(_stock(**{which: texts[which]}))


def test_stock_length_counts_stocks_line_ends():
    step = _Step({"P": {"stock": "ab\ncd\n" + PROMPT}})
    assert OC.stock_length(step, "P") == len("ab\n\rcd\n\r")
    bare = _Step({"P": {"stock": "ab" + normalize.BARE_LF + "\n" + PROMPT}})
    with pytest.raises(ScenarioError):
        OC.stock_length(bare, "P")


# -- the harness pieces: a stuck reader and the log check ------------------------


class _LogServer:
    def __init__(self, text=""):
        self.text = text

    def log_text(self):
        return self.text


def _session(servers=None):
    servers = servers or {side: _LogServer() for side in report.SIDES}
    return scenario.Session(servers, report.RunRecord(scenario="unit", seed=1, epoch=0), timeout=2)


@pytest.fixture
def listener():
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    sock.listen(4)
    yield sock
    sock.close()


def _accept_for(listener, client):
    """The server end of ``client``'s connection."""
    listener.settimeout(2)
    conn, peer = listener.accept()
    assert peer == client.sock.getsockname()
    return conn


def test_a_small_rcvbuf_is_set_on_the_connection(listener):
    client = Client("stock", listener.getsockname()[1], 2, rcvbuf=OC.STALL_RCVBUF)
    conn = _accept_for(listener, client)
    try:
        assert client.sock.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF) <= 2 * OC.STALL_RCVBUF  # Linux doubles it
        conn.sendall(b"hello\n")
        client.reading = False
        assert client.pump(0.2) is False and client.text == ""
        client.reading = True
        assert client.pump(1.0) is True and client.text == "hello\n"
    finally:
        conn.close()
        client.close()


def test_a_stalled_player_is_read_only_at_unstall_and_only_its_close_is_compared(listener):
    port = listener.getsockname()[1]
    s = _session()
    clients, conns = {}, {}
    for side in report.SIDES:
        clients[side] = Client(side, port, 2, rcvbuf=OC.STALL_RCVBUF)
        conns[side] = _accept_for(listener, clients[side])
    s.players["P"] = clients
    try:
        stall = s.stall("P")
        assert stall.passes == {"stock": 0, "port": 0} and not stall.outputs
        conns["stock"].sendall(b"x" * 1000)
        conns["port"].sendall(b"y" * 1000)
        time.sleep(0.05)
        s._finish(s._begin("a step while stalled", "step"))  # pumps every client, as each pass does
        assert clients["stock"].text == clients["port"].text == ""
        conns["stock"].close()  # stock closes it; the port keeps it open
        step = s.unstall("P", quiet=0.2)
        assert step.outputs["P"] == {"stock": scenario.CLOSED, "port": ""}  # the 1000 bytes are not compared
        assert step.note == (
            "Read after the stall: stock 1000 bytes, then the server closed it, port 1000 bytes, still open."
        )
        hunks = report.analyze(s.run).steps[-1].hunks
        assert [(h.hunk.kind, h.hunk.stock) for h in hunks] == [("stock only", ["[connection closed]"])]
        assert "P" in s.players and clients["port"].reading  # read as usual again
    finally:
        for side in report.SIDES:
            conns[side].close()
            clients[side].close()


def test_both_closes_give_the_same_outcome(listener):
    port = listener.getsockname()[1]
    s = _session()
    clients = {side: Client(side, port, 2, rcvbuf=OC.STALL_RCVBUF) for side in report.SIDES}
    conns = {}
    try:
        conns = {side: _accept_for(listener, clients[side]) for side in report.SIDES}
        s.players["P"] = clients
        s.stall("P")
        for side, data in (("stock", b"a" * 50000), ("port", b"b" * 50000)):
            conns[side].setblocking(False)
            try:
                conns[side].send(data)  # more than the small receive buffer: the rest waits in the sender
            except BlockingIOError:
                pass
            conns[side].close()
        step = s.unstall("P", quiet=1.0)
        assert step.outputs["P"] == {"stock": scenario.CLOSED, "port": scenario.CLOSED}
        assert "P" not in s.players
        assert report.analyze(s.run).steps[-1].hunks == []
    finally:
        for side in report.SIDES:
            if side in conns:
                conns[side].close()
            clients[side].close()


def test_logs_compares_the_matches_written_since_the_last_check():
    servers = {
        "stock": _LogServer("Tue Nov 14 22:13:20 2023 :: [*****] BUG: buffer overflow past size 16384\n"),
        "port": _LogServer("11/14/2023 ERROR    [rom24.game_utils.add:622] buffer overflow past size 16384\n"),
    }
    s = _session(servers)
    key = "log /%s/" % OC.OVERFLOW_LOG
    first = s.logs(OC.OVERFLOW_LOG)
    assert first.outputs == {
        key: {"stock": "buffer overflow past size 16384\n", "port": "buffer overflow past size 16384\n"}
    }
    servers["stock"].text += "Tue :: [*****] BUG: buffer overflow past size 1024\n"
    second = s.logs(OC.OVERFLOW_LOG)
    assert second.outputs == {key: {"stock": "buffer overflow past size 1024\n", "port": "[no line]\n"}}
    analysis = report.analyze(s.run)
    assert analysis.steps[0].hunks == [] and len(analysis.steps[1].hunks) == 1


# -- the committed report: each claimed branch printed its own text ---------------

REPORT = (
    pathlib.Path(__file__).resolve().parents[2] / "docs" / "superpowers" / "audits" / "2026-10-14-diff-output_caps.md"
)
STEP_RE = re.compile(r"^### Step \d+: `(?P<label>.*)`$", re.M)


def _sections():
    """(label, text) for each step of the committed report, in order."""
    text = REPORT.read_text()
    heads = list(STEP_RE.finditer(text))
    ends = [m.start() for m in heads[1:]] + [text.index("\n## Triage")]
    return [(m["label"], text[m.end() : end]) for m, end in zip(heads, ends)]


# (step label, text that only the claimed branch prints)
PRESENT = [
    ("Harnessimp: mwhere conan", "221) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School"),
    ("Harnessimp: say %s" % OC.STILL_OPEN, "You say 'The link is still open.'"),
    ("Harnessimp: combine", "Long inventory selected."),
    ("Harnessimp: look in bag", "A bag holds:"),
    ("Afker: replay", "Witness tells you 'Tell 65 of"),
    ("Afker: replay", "You have no tells to replay."),
    ("Afker: (empty line, page 3)", "Witness tells you 'Tell 65 of"),
    ("logs: /%s/" % OC.OVERFLOW_LOG, "buffer overflow past size 16384"),
    ("Stuckimp: unstall (read to the close)", "[connection closed]"),
    ("logs: /%s/" % OC.CLOSE_LOG, "Buffer overflow. Closing."),
    ("login Stuckimp", "Reconnecting. Type replay to see missed tells."),
]


def test_the_report_is_clean():
    assert "| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace)," in REPORT.read_text()


@pytest.mark.parametrize("label, text", PRESENT)
def test_the_report_shows_each_branch_by_its_own_text(label, text):
    assert any(label == got and text in body for got, body in _sections()), (label, text)


def test_the_report_shows_the_cuts_and_nothing_past_them():
    sections = _sections()
    mwhere = [body for label, body in sections if label == "Harnessimp: mwhere conan"]
    assert len(mwhere) == 1 and "222) [ 9546]" not in mwhere[0]
    replays = [body for label, body in sections if label.startswith("Afker:")]
    assert not any("Tell 66 of" in body for body in replays)
    logs = [body for label, body in sections if label == "logs: /%s/" % OC.OVERFLOW_LOG]
    assert len(logs) == 4 and all(body.count("buffer overflow past size 16384") == 1 for body in logs)


def test_the_report_shows_the_bag_as_128_bread_lines_then_the_prompt():
    """The 129th bread is cut off. The last kept line has no line end of
    its own, so the prompt follows it with no empty line between."""
    (body,) = [body for label, body in _sections() if label == "Harnessimp: look in bag"]
    block = body.split("```text\n", 1)[1].split("\n```", 1)[0].split("\n")
    assert block[0] == "A bag holds:" and block[-1].startswith("<<")
    breads = block[1:-1]
    assert len(breads) == 128 and all(line.startswith("a bread with a long label") for line in breads)  # no empty line


def test_the_report_shows_one_close_at_the_end_of_the_stall():
    sections = _sections()
    closes = [i for i, (label, body) in enumerate(sections) if OC.LOST_LINK in body]
    assert len(closes) == 1
    label, body = sections[closes[0]]
    assert label in ("Stuckimp: %s" % OC.MWHERE, "Stuckimp: %s" % OC.LOOK_BOX)
    assert "Timing hunk" not in body and "NOT ALLOWED" not in body
    assert sections[closes[0] + 1][0] == "Stuckimp: unstall (read to the close)"
    assert "then the server closed it, port" in sections[closes[0] + 1][1]
