"""The Task 17 reports reach the branches the task report claims (parity
wave 4, Task 17; Diff Protocol step 7).

A sweep step that returns early matches stock just as well as one that
runs its branch, so a matching report alone does not prove a branch ran.
Each check names a step of a committed report and the text that only the
claimed branch prints, or (``absent``) a text that must not be there.

A check picks its step by label. ``nth`` picks one of the steps with that
label (0 the first, -1 the last); with no ``nth`` any of them will do.
``after`` (a label, or a label and its nth) keeps only the steps after
that step; ``nth`` then counts among them. ``player`` reads only that
player's part of the step.
"""

import gzip
import pathlib
import re
from dataclasses import dataclass

import pytest

from tools.difftest.scenarios import notes

AUDITS = pathlib.Path(__file__).resolve().parents[2] / "docs" / "superpowers" / "audits"
STEP_RE = re.compile(r"^### Step (?P<index>\d+): `(?P<label>.*)`$", re.M)
PLAYER_RE = re.compile(r"^#### (?P<player>\S+)$", re.M)


@dataclass(frozen=True)
class Claim:
    report: str
    label: str
    text: str
    nth: int = None
    after: str = None
    player: str = None
    absent: bool = False

    def __str__(self):
        where = "%s %r" % (self.report, self.label)
        if self.nth is not None:
            where += " #%d" % self.nth
        if self.after:
            where += " after %r" % (self.after,)
        if self.player:
            where += " (%s)" % self.player
        return "%s %s %r" % (where, "lacks" if self.absent else "prints", self.text)


def _report_text(name):
    for suffix, read in (
        (".md", pathlib.Path.read_text),
        (".md.gz", lambda p: gzip.decompress(p.read_bytes()).decode()),
    ):
        path = AUDITS / ("2026-10-12-diff-%s%s" % (name, suffix))
        if path.is_file():
            return read(path)
    pytest.skip("no report for %s" % name)


def _steps(name):
    """[(label, body)] in order; the body leaves out the "### Step" line,
    so a label that holds the text cannot pass a check."""
    text = _report_text(name)
    found = list(STEP_RE.finditer(text))
    out = []
    for index, match in enumerate(found):
        end = found[index + 1].start() if index + 1 < len(found) else len(text)
        body_start = text.index("\n", match.start()) + 1
        out.append((match.group("label"), text[body_start:end]))
    return out


def _player_part(body, player):
    marks = list(PLAYER_RE.finditer(body))
    for index, match in enumerate(marks):
        if match.group("player") == player:
            end = marks[index + 1].start() if index + 1 < len(marks) else len(body)
            return body[match.end() : end]
    return ""


def _bodies(claim):
    steps = _steps(claim.report)
    if claim.after is not None:
        after, after_nth = claim.after if isinstance(claim.after, tuple) else (claim.after, 0)
        starts = [i for i, (label, _) in enumerate(steps) if label == after]
        assert starts, "no step %r in %s" % (after, claim.report)
        steps = steps[starts[after_nth] + 1 :]
    bodies = [body for label, body in steps if label == claim.label]
    if claim.nth is not None:
        bodies = [bodies[claim.nth]] if -len(bodies) <= claim.nth < len(bodies) else []
    assert bodies, "no step for %s" % claim
    if claim.player:
        bodies = [_player_part(body, claim.player) for body in bodies]
    return bodies


LONG_27 = "Quillon: note + %s" % notes._long_line(notes.LONG_LINES + 1)

CLAIMS = [
    # notes: the empty boards (note.c parse_note 583-691) and the L7 penalty command
    Claim("notes", "Quillon: note list", "There are no notes for you.", nth=0),
    Claim("notes", "Quillon: idea list", "There are no ideas for you.", nth=0),
    Claim("notes", "Quillon: news list", "There is no news for you.", nth=0),
    Claim("notes", "Quillon: changes list", "There are no changes for you.", nth=0),
    Claim("notes", "Heraldo: penalty list", "There are no penalties for you.", nth=0),
    Claim("notes", "Quillon: note read", "You have no unread notes.", nth=0),
    Claim("notes", "Quillon: idea read", "You have no unread ideas.", nth=0),
    Claim("notes", "Quillon: note remove 0", "There aren't that many notes.", nth=0),
    Claim("notes", "Quillon: penalty", "Huh?", nth=0),
    Claim("notes", "Quillon: unread", "You have no unread notes.", nth=0),
    # notes: composing
    Claim("notes", "Quillon: note show", "You have no note in progress.", nth=0),
    Claim("notes", "Quillon: note post", "You have no note in progress.", nth=0),
    Claim("notes", "Quillon: note -", "No lines left to remove.", nth=0),
    Claim("notes", "Quillon: note post", "You need to provide a recipient (name, all, or immortal).", nth=1),
    Claim("notes", "Quillon: note post", "You need to provide a subject.", nth=2),
    Claim("notes", "Quillon: note show", "Quillon: Plans for the-weekend", nth=3),
    Claim("notes", "Quillon: note show", "Second line, with a tilde-here.", nth=3),
    Claim("notes", "Quillon: note show", "A line to take back.", nth=3),
    Claim("notes", "Quillon: note show", "A line to take back.", nth=4, absent=True),
    Claim("notes", "Quillon: idea show", "You aren't working on that kind of note.", nth=1),
    Claim("notes", "Quillon: idea post", "You aren't working on that kind of note.", nth=0),
    Claim("notes", "Quillon: idea + An idea line.", "You already have a different note in progress."),
    Claim("notes", "Quillon: idea -", "You already have a different note in progress."),
    Claim("notes", "Quillon: news show", "You aren't high enough level to write news."),
    Claim("notes", "Quillon: note format", "You can't do that."),
    Claim("notes", "Quillon: note forward 0 Perusa", "You can't do that."),
    Claim("notes", "Quillon: note list", "[  0 ] Quillon: Plans for the-weekend", nth=1),
    Claim("notes", "Quillon: note clear", "Ok.", nth=0),
    # notes: reading, and is_note_to's branches (note.c 343-360)
    Claim("notes", "Perusa: unread", "You have 2 new notes waiting.", nth=0),
    Claim("notes", "Perusa: note list", "[  0N] Quillon: Plans for the-weekend", nth=0),
    Claim("notes", "Perusa: note read", "[  0] Quillon: Plans for the-weekend", nth=0),
    Claim("notes", "Perusa: note", "[  1] Quillon: For everyone"),
    Claim("notes", "Perusa: note read 7", "There aren't that many notes."),
    Claim("notes", "Perusa: note read abc", "Read which number?"),
    Claim("notes", "Perusa: note read -", "[  0] Quillon: Plans for the-weekend"),
    Claim("notes", "Perusa: note read +", "[  0] Quillon: Plans for the-weekend"),
    Claim("notes", "Perusa: note read ~", "[  0] Quillon: Plans for the-weekend"),
    Claim("notes", "Perusa: note read 0 ", "Read which number?"),
    Claim("notes", "Harnessimp: note remove -", "Ok."),
    Claim("notes", "Perusa: note read n", "You have no unread notes."),
    Claim("notes", "Clansa: note list", "Quillon: Clan business", nth=0),
    Claim("notes", "Witnessa: note list", "Clan business", nth=0, absent=True),
    Claim("notes", "Witnessa: note list", "To the gods", nth=0, absent=True),
    Claim("notes", "Harnessimp: note list", "Quillon: To the gods", nth=0),
    # notes: removing (note.c 693-741, note_remove 395-416)
    Claim("notes", "Harnessimp: note delete", "Note delete which number?"),
    Claim("notes", "Harnessimp: note delete 9", "There aren't that many notes."),
    Claim("notes", "Harnessimp: note delete 1", "Ok."),
    Claim("notes", "Quillon: note delete 0", "You can't do that."),
    Claim("notes", "Perusa: note remove", "Note remove which number?"),
    Claim("notes", "Perusa: note remove 0", "Ok."),
    Claim("notes", "Witnessa: note read 0", "To: witnessa", nth=0),
    # notes: the other boards and unread's lines (note.c do_unread 73-123)
    Claim("notes", "Perusa: unread", "You have 1 unread idea to peruse."),
    Claim("notes", "Perusa: unread", "You have 3 unread ideas to peruse."),
    Claim("notes", "Quillon: idea remove 2", "Ok."),
    Claim("notes", "Perusa: idea list", "A third idea", nth=0, absent=True),
    Claim("notes", "Quillon: news + A mortal's news.", "You aren't high enough level to write news."),
    Claim("notes", "Perusa: unread", "There is 1 new news article waiting."),
    Claim("notes", "Perusa: unread", "There are 2 new news articles waiting."),
    Claim("notes", "Heraldo: changes + A change.", "You aren't high enough level to write changes."),
    Claim("notes", "Perusa: unread", "There is 1 change waiting to be read."),
    Claim("notes", "Perusa: unread", "There are 2 changes waiting to be read."),
    Claim("notes", "Harnessimp: unread", "1 penalty has been added."),
    Claim("notes", "Harnessimp: unread", "2 penalties have been added."),
    Claim("notes", "Perusa: penalty", "Huh?"),
    Claim("notes", LONG_27, "Note too long."),
    # notes: the nanny's unread at login (comm.c 2129), then three boots
    Claim("notes", "login Perusa", "You have 1 new note waiting.", nth=1),
    Claim("notes", "Perusa: note list", "Quillon: Plans for the-weekend", nth=-3),
    Claim("notes", "Witnessa: note read 0", "To: Perusa Witnessa", nth=-1),
    Claim("notes", "Harnessimp: note list", "There are no notes for you.", nth=-2),
    Claim("notes", "Harnessimp: idea list", "Quillon: An idea for later", nth=-2),
    Claim("notes", "Perusa: note list", "Quillon: Day fifteen", nth=-1),
    Claim("notes", "Perusa: idea list", "Quillon: A fresh idea", nth=-1),
    Claim("notes", "Perusa: idea list", "Quillon: An idea for later", nth=-1, absent=True),
    Claim("notes", "Harnessimp: penalty list", "Heraldo: Quillon", nth=-1),
    Claim("notes", "Perusa: news list", "Heraldo: Big news", nth=-1),
    # bans: logins from 127.0.0.2 (ban.c check_ban 104-131; comm.c 931-937, 1593-1598, 1632-1638)
    Claim("bans", "login Regulara from 127.0.0.2", "Regulara@127.0.0.2 has connected.", nth=0),
    Claim("bans", "Harnessimp: ban 127.0.0.2*", "127.0.0.2 has been banned."),
    Claim("bans", "login Regulara as Refused from 127.0.0.2", "Your site has been banned from this mud.", nth=0),
    Claim("bans", "login Regulara as Refused from 127.0.0.2", "Your site has been banned from this mud.", nth=1),
    Claim("bans", "login Regulara as Refused from 127.0.0.2", "Your site has been banned from this mud.", nth=2),
    Claim("bans", "login Newcomera as Refusednew from 127.0.0.2", "Your site has been banned from this mud.", nth=2),
    Claim("bans", "login Regulara as Exact from 127.0.0.2", "The game is wizlocked."),
    Claim("bans", "login Regulara as Exact from 127.0.0.2", "Your site has been banned from this mud."),
    Claim("bans", "login Regulara as Middle from 127.0.0.25", "Your site has been banned from this mud."),
    Claim("bans", "login Newcomera as Newbie from 127.0.0.2", "New players are not allowed from your site."),
    Claim("bans", "login Regulara as Unpermitted from 127.0.0.2", "Your site has been banned from this mud."),
    Claim("bans", "login Newcomera as Unpermittednew from 127.0.0.2", "Your site has been banned from this mud."),
    Claim("bans", "login Permitta from 127.0.0.2", "Welcome to ROM"),
    Claim("bans", "Harnessimp: ban", "perm", nth=-3),
    Claim("bans", "Harnessimp: ban", "temp", nth=-3, absent=True),
    Claim("bans", "login Regulara as Stillbanned from 127.0.0.2", "Your site has been banned from this mud."),
    Claim("bans", "Harnessimp: allow 127.0.0.2", "Ban on 127.0.0.2 lifted.", nth=-1),
    Claim("bans", "Harnessimp: ban", "127.0.0.2*", nth=-1, absent=True),
    Claim("bans", "Harnessimp: ban", "*.0.0.25", nth=-1),
    Claim("bans", "login Regulara as Unpermitted25 from 127.0.0.25", "Your site has been banned from this mud."),
    Claim("bans", "login Permitta from 127.0.0.25", "Welcome to ROM"),
    # music (music.c do_play 218-350, song_update 45-154)
    Claim("music", "Bopper: play", "Play what?", nth=0),
    Claim("music", "Bopper: play list", "You see nothing to play.", nth=0),
    Claim("music", "Bopper: play list", "The juke has the following songs available:", nth=1),
    Claim("music", "Bopper: play list artist frank", "Frank Zappa"),
    Claim("music", "Bopper: play list artist frank", "U2", absent=True),
    Claim("music", "Bopper: play bullet", "You see nothing to play.", nth=0),
    Claim("music", "Bopper: play bullet", "Coming right up.", nth=1),
    Claim("music", "Bopper: play bullet", "The jukebox is full up right now.", nth=2),
    Claim("music", "Bopper: play nosuchsong", "That song isn't available."),
    Claim("music", "Bopper: play bul", "Coming right up."),
    Claim("music", "step 96", "The juke starts playing U2, Bullet the Blue Sky.", after="Bopper: play bul", nth=0),
    Claim("music", "step 48", "The juke bops:", after="Bopper: north", nth=0, player="Bopper"),
    Claim("music", "step 72", "The juke bops:", after="Bopper: put juke bag", nth=0, player="Bopper", absent=True),
    Claim(
        "music",
        "step 96",
        "The juke starts playing Frank Zappa, Camarillo Brillo.",
        after=("Harnessimp: load obj 3200", 1),
        nth=0,
    ),
    Claim("music", "Harnessimp: play loud bullet", "Coming right up.", nth=0),
    Claim(
        "music",
        "step 72",
        "Music: U2, Bullet the Blue Sky",
        after="Harnessimp: play loud bullet",
        nth=0,
        player="Listener",
    ),
    Claim("music", "step 72", "Music:", after="Harnessimp: play loud bullet", nth=0, player="Muted", absent=True),
    Claim("music", "step 72", "Music:", after="Harnessimp: play loud bullet", nth=0, player="Hushed", absent=True),
    Claim("music", "Harnessimp: play loud bullet", "The jukebox is full up right now.", nth=1),
    Claim("music", "Bopper: play loud bullet", "The jukebox is full up right now."),
    Claim(
        "music",
        "step 96",
        "Music: Frank Zappa, Camarillo Brillo",
        after="Harnessimp: rngseed 174007",
        player="Listener",
    ),
    # persist (save.c fwrite_char, fwrite_obj, fwrite_pet and their readers)
    Claim("persist", "Keepsake: buy wolf Shadow", "Enjoy your pet."),
    Claim("persist", "Keepsake: score", "Keepsake the Keeper of Small Things", nth=-1),
    Claim("persist", "Keepsake: score", "Wimpy set to 40 hit points.", nth=-1),
    Claim("persist", "Keepsake: affects", "Spell: sanctuary", nth=-1),
    Claim("persist", "Keepsake: affects", "Spell: frenzy", nth=-1),
    Claim("persist", "Keepsake: alias", "sayhi:  say Hello there!", nth=-1),
    Claim("persist", "Keepsake: equipment", "<worn about body>   a standard issue cape", nth=-1),
    Claim("persist", "Keepsake: look in bag", "a box", nth=-1),
    Claim("persist", "Keepsake: look in box", "a dagger", nth=-1),
    Claim("persist", "Harnessimp: stat mob shadow", "Gold: 7", nth=-1),
    Claim("persist", "Harnessimp: stat mob shadow", "Spell: 'armor'", nth=-1),
    Claim("persist", "Keepsake: sayhi", "You say 'Hello there!", nth=-1),
    # weather (update.c weather_update 467-600; db.c area_update 1172-1206; magic.c 902-946)
    Claim("weather", "Harnessimp: cast 'call lightning'", "You must be out of doors.", nth=0),
    Claim("weather", "Harnessimp: cast 'call lightning'", "Your lightning bolt", nth=1),
    Claim("weather", "Harnessimp: cast 'call lightning'", "The beggar is DEAD!!", nth=1),
    Claim("weather", "Harnessimp: cast 'call lightning'", "You need bad weather.", nth=-1),
    Claim("weather", "step 240", "The sun slowly disappears in the west."),
    Claim("weather", "step 240", "The night has begun."),
    Claim("weather", "step 240", "The day has begun."),
    Claim("weather", "step 240", "The sun rises in the east."),
    Claim("weather", "step 240", "It starts to rain."),
    Claim("weather", "step 240", "Lightning flashes in the sky."),
    Claim("weather", "step 240", "The sky is getting cloudy."),
    Claim("weather", "step 240", "Arachnos has just been reset."),
    Claim("weather", "step 240", "New Ofcol has just been reset."),
    Claim("weather", "step 240", "Midgaard has just been reset."),
    Claim("weather", "Stormy: weather", "The sky is rainy"),
]


@pytest.mark.parametrize("claim", CLAIMS, ids=str)
def test_the_claimed_branch_prints_its_own_text(claim):
    bodies = _bodies(claim)
    if claim.absent:
        assert not any(claim.text in body for body in bodies), str(claim)
    else:
        assert any(claim.text in body for body in bodies), str(claim)
