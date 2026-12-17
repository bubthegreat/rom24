"""The help, socials and communication sweeps (tools/difftest/scenarios/
help_keywords.py, socials.py, communication.py and _stock_text.py; parity
wave 4, Task 12). Pure Python: a recording session stands in for the two
servers, and small area files for the git-ignored stock areas."""

from tools.difftest.scenarios import _stock_text, communication, help_keywords, socials

HELP_ARE = """#AREA
help.are~
Help~
{ 1 1} Tester  helps~
0 0

#HELPS
-1 DIKU~
.   Original game idea [God]
~
0 'ACID BLAST' FIREBALL
  'MAGIC MISSILE'~
Magic text.
~
52 IMOTD~
Welcome Immortal!
~
0 $~

#$
"""

GROUP_ARE = """#HELPS
0 FIREBALL GROUPS~
Group text.
~
0 $~

#$
"""

SOCIAL_ARE = """#SOCIALS

gack
Gaaack!
$n gacks with dismay!
Appalled, you gack at $N.
$n gacks expressively, shooting $N a dismayed look.
$n gacks, and looks your way, dismayed.
That person isn't here.
*GACK!*
Appalled, $n gacks at $mself!

kiss 0 0
Isn't there someone you want to kiss?
$
You kiss $M.
$n kisses $N.
$n kisses you.
Never around when required.
All the lonely people :(
#

stroke 1 0
You stroke the air vaguely.
$n makes vague stroking motions.
You gently stroke $S inner thigh.
$N exhales sharply and suddenly.
$n gently strokes your inner thigh.
Maybe you should practice on yourself first.
You are about to do something you'd rather not be caught doing.
"""
# stock social.are 852: "# " with a space (written here so no editor strips it)
SOCIAL_ARE += "# \n\n#0\n"


def _areas(tmp_path, monkeypatch):
    (tmp_path / "area.lst").write_text("help.are\nmissing.are\ngroup.are\nsocial.are\n$\n")
    (tmp_path / "help.are").write_text(HELP_ARE)
    (tmp_path / "group.are").write_text(GROUP_ARE)
    (tmp_path / "social.are").write_text(SOCIAL_ARE)
    monkeypatch.setattr(_stock_text, "AREA_DIR", tmp_path)


def test_helps_are_read_as_db_c_load_helps_reads_them(tmp_path, monkeypatch):
    """db.c load_helps 428-458: <level> <keywords>~ <text>~ until a keyword
    that starts with "$", each #HELPS section in area.lst order."""
    _areas(tmp_path, monkeypatch)
    assert _stock_text.helps() == [
        ("help.are", -1, "DIKU"),
        ("help.are", 0, "'ACID BLAST' FIREBALL\n  'MAGIC MISSILE'"),
        ("help.are", 52, "IMOTD"),
        ("group.are", 0, "FIREBALL GROUPS"),
    ]


def test_keyword_words_split_as_one_argument_does():
    """interp.c one_argument: a word in quotes runs to its closing quote."""
    assert _stock_text.keyword_words("'ACID BLAST' FIREBALL\n  'MAGIC MISSILE'") == [
        "ACID BLAST",
        "FIREBALL",
        "MAGIC MISSILE",
    ]
    assert _stock_text.keyword_words("! ; 'NOTE'") == ["!", ";", "NOTE"]


def test_socials_are_read_as_db2_c_load_socials_reads_them(tmp_path, monkeypatch):
    """db2.c load_socials 50-171: "$" is an empty message, "#" ends the
    social early, and "# " (with a space) is a message."""
    _areas(tmp_path, monkeypatch)
    found = _stock_text.socials()
    assert [s["name"] for s in found] == ["gack", "kiss", "stroke"]
    kiss = found[1]
    assert kiss["others_no_arg"] is None
    assert kiss["char_auto"] == "All the lonely people :("
    assert kiss["others_auto"] is None
    assert found[2]["others_auto"] == "# "


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=()):
        self.calls.append(("login", name))

    def cmd(self, who, line):
        self.calls.append(("cmd", who, line))

    def send(self, who, line, passes=1):
        self.calls.append(("send", who, line))

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def drop(self, who):
        self.calls.append(("drop", who))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))


def test_the_help_sweep_types_each_keyword_word_once(tmp_path, monkeypatch):
    _areas(tmp_path, monkeypatch)
    recorder = Recorder()
    help_keywords.steps(recorder)
    imp = [c[2] for c in recorder.calls if c[0] == "cmd" and c[1] == help_keywords.IMP and c[2].startswith("help ")]
    stock_words = ["DIKU", "ACID BLAST", "FIREBALL", "MAGIC MISSILE", "IMOTD", "GROUPS"]
    assert imp[: len(stock_words)] == ["help %s" % w for w in stock_words]
    mortal = [c[2] for c in recorder.calls if c[0] == "cmd" and c[1] == help_keywords.MORTAL]
    assert mortal[:4] == ["scroll 0", "help DIKU", "help ACID BLAST", "help IMOTD"]
    assert ("cmd", help_keywords.IMP, "scroll 0") in recorder.calls


def test_the_socials_sweep_types_each_social_three_ways(tmp_path, monkeypatch):
    _areas(tmp_path, monkeypatch)
    recorder = Recorder()
    socials.steps(recorder)
    actor = [c[2] for c in recorder.calls if c[0] == "cmd" and c[1] == socials.ACTOR]
    victim = socials.VICTIM.lower()
    for name in ("gack", "kiss", "stroke"):
        at = actor.index(name)
        assert actor[at : at + 3] == [name, "%s self" % name, "%s %s" % (name, victim)]
    for who in (socials.ACTOR, socials.VICTIM, socials.WATCHER):
        assert ("login", who) in recorder.calls


def test_the_communication_sweep_waits_out_each_shout_and_sends_while_afk():
    """A shout sets a wait of 12 (act_comm.c 788), so the shouter's next line
    waits it out first. An AFK player's prompt is "<AFK> ", so its own lines
    go with send until it comes back."""
    recorder = Recorder()
    communication.steps(recorder)
    calls = recorder.calls
    for i, call in enumerate(calls):
        if call[0] == "cmd" and call[2].startswith("shout ") and call[1] == communication.TALKER:
            if call[2] in ("shout Too low to shout.", "shout Muted."):
                continue  # refused: no wait state
            assert calls[i + 1] == ("wait", communication.TALKER), call
    afk = [i for i, c in enumerate(calls) if c[1:] == (communication.HEARER, "afk")]
    assert len(afk) == 2 and all(calls[i][0] == "send" for i in afk)
    between = calls[afk[0] : afk[1] + 1]
    assert not [c for c in between if c[0] == "cmd" and c[1] == communication.HEARER]
