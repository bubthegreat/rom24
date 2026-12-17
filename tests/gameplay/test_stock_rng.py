"""Wave 4 Task 7: the stock random number generator.

Stock ROM 2.4b6 draws every roll through db.c number_mm() (3053-3077),
which is `random() >> 6`: glibc's random(), seeded once by init_mm()
(3027-3051) with `srandom(time(NULL)^getpid())`. The helpers number_fuzzy,
number_range, number_percent, number_door, number_bits and dice
(db.c 2938-3098) all draw through number_mm.

The port drew its rolls from Python's `random` module, so the same seed
gave other rolls than stock. Now `rom24.stock_rng` is glibc's generator,
bit for bit, and `game_utils` has the stock helpers on top of it. A port
and a stock server seeded alike make the same rolls for the same calls.

The oracles here are the real ones: glibc itself (through ctypes), and
db.c's helper bodies compiled with gcc. Any mismatch is a port bug.
"""

import ast
import ctypes
import pathlib
import shutil
import subprocess

import pytest

from rom24 import db, game_utils, stock_rng

ROOT = pathlib.Path(__file__).resolve().parents[2]


def _libc():
    try:
        libc = ctypes.CDLL("libc.so.6")
    except OSError:
        pytest.skip("needs glibc (libc.so.6)")
    libc.random.restype = ctypes.c_long
    return libc


@pytest.mark.parametrize("seed", [0, 1, 7, 1234, 2**31 - 1, 2**31, 2**32 - 1, 0xDEADBEEF])
def test_matches_glibc(seed):
    libc = _libc()
    libc.srandom(ctypes.c_uint(seed))
    stock_rng.srandom(seed)
    assert [stock_rng.random() for _ in range(2000)] == [libc.random() for _ in range(2000)]


def test_number_mm_is_random_shifted_six_and_counts_each_call():
    """db.c number_mm: `return random() >> 6;`. The harness counter
    (0002-harness.patch) counts every call."""
    libc = _libc()
    libc.srandom(ctypes.c_uint(99))
    stock_rng.srandom(99)
    before = stock_rng.calls
    assert [game_utils.number_mm() for _ in range(50)] == [libc.random() >> 6 for _ in range(50)]
    assert stock_rng.calls == before + 50


# --- db.c's helpers, compiled: the oracle for Review Focus 3 ----------------

# db.c 2938-3098, copied verbatim, with the harness patch's counter in
# number_mm (0002-harness.patch). UMAX is merc.h's.
_ORACLE_C = r"""
#include <stdio.h>
#include <stdlib.h>

#define UMAX(a, b)		((a) > (b) ? (a) : (b))

static long rng_calls;

long number_mm( void )
{
    rng_calls++;
    return random() >> 6;
}

int number_bits( int width )
{
    return number_mm( ) & ( ( 1 << width ) - 1 );
}

int number_fuzzy( int number )
{
    switch ( number_bits( 2 ) )
    {
    case 0:  number -= 1; break;
    case 3:  number += 1; break;
    }

    return UMAX( 1, number );
}

int number_range( int from, int to )
{
    int power;
    int number;

    if (from == 0 && to == 0)
	return 0;

    if ( ( to = to - from + 1 ) <= 1 )
	return from;

    for ( power = 2; power < to; power <<= 1 )
	;

    while ( ( number = number_mm() & (power -1 ) ) >= to )
	;

    return from + number;
}

int number_percent( void )
{
    int percent;

    while ( (percent = number_mm() & (128-1) ) > 99 )
	;

    return 1 + percent;
}

int number_door( void )
{
    int door;

    while ( ( door = number_mm() & (8-1) ) > 5)
	;

    return door;
}

int dice( int number, int size )
{
    int idice;
    int sum;

    switch ( size )
    {
    case 0: return 0;
    case 1: return number;
    }

    for ( idice = 0, sum = 0; idice < number; idice++ )
	sum += number_range( 1, size );

    return sum;
}

static int run_case( int c )
{
    switch ( c )
    {
    case 0:  return number_range( -5, 5 );
    case 1:  return number_range( 1, 100 );
    case 2:  return number_range( 10, 3 );
    case 3:  return number_range( 0, 0 );
    case 4:  return number_range( 0, 100000000 );
    case 5:  return number_range( -1000000, 1000000 );
    case 6:  return number_percent( );
    case 7:  return number_door( );
    case 8:  case 9: case 10: case 11: case 12: case 13: case 14:
             return number_bits( c - 8 );
    case 15: case 16: case 17: case 18:
             return number_fuzzy( c - 15 );
    case 19: return dice( 3, 6 );
    case 20: return dice( 0, 6 );
    case 21: return dice( 3, 0 );
    case 22: return dice( 3, 1 );
    }
    return -999999;
}

int main( int argc, char **argv )
{
    unsigned int seed = (unsigned int) strtoul( argv[1], NULL, 10 );
    int ncases = atoi( argv[2] );
    int c, i;

    for ( c = 0; c < ncases; c++ )
    {
	srandom( seed );
	rng_calls = 0;
	for ( i = 0; i < 500; i++ )
            printf( "%d ", run_case( c ) );
	printf( "| %ld\n", rng_calls );
    }
    return 0;
}
"""

# The port's side of each C case, in the same order.
_CASES = (
    [
        ("number_range(-5, 5)", lambda: game_utils.number_range(-5, 5)),
        ("number_range(1, 100)", lambda: game_utils.number_range(1, 100)),
        ("number_range(10, 3)", lambda: game_utils.number_range(10, 3)),
        ("number_range(0, 0)", lambda: game_utils.number_range(0, 0)),
        ("number_range(0, 100000000)", lambda: game_utils.number_range(0, 100000000)),
        ("number_range(-1000000, 1000000)", lambda: game_utils.number_range(-1000000, 1000000)),
        ("number_percent()", lambda: game_utils.number_percent()),
        ("number_door()", lambda: game_utils.number_door()),
    ]
    + [("number_bits(%d)" % w, (lambda w=w: game_utils.number_bits(w))) for w in range(7)]
    + [("number_fuzzy(%d)" % n, (lambda n=n: game_utils.number_fuzzy(n))) for n in range(4)]
    + [
        ("dice(3, 6)", lambda: game_utils.dice(3, 6)),
        ("dice(0, 6)", lambda: game_utils.dice(0, 6)),
        ("dice(3, 0)", lambda: game_utils.dice(3, 0)),
        ("dice(3, 1)", lambda: game_utils.dice(3, 1)),
    ]
)


@pytest.fixture(scope="module")
def c_oracle(tmp_path_factory):
    """db.c's helpers built with gcc. This needs gcc only, not the stock
    C build, so it is not a stock_c test."""
    gcc = shutil.which("gcc")
    if gcc is None:
        pytest.skip("needs gcc")
    work = tmp_path_factory.mktemp("rng_oracle")
    source = work / "oracle.c"
    source.write_text(_ORACLE_C)
    binary = work / "oracle"
    subprocess.run([gcc, "-O0", "-w", "-o", str(binary), str(source)], check=True)
    return binary


def _oracle_rows(binary, seed):
    out = subprocess.run([str(binary), str(seed), str(len(_CASES))], check=True, capture_output=True, text=True).stdout
    rows = []
    for line in out.splitlines():
        values, calls = line.split("|")
        rows.append(([int(v) for v in values.split()], int(calls)))
    return rows


@pytest.mark.parametrize("seed", [1, 7, 99])
def test_helpers_match_a_c_oracle(c_oracle, seed):
    """500 calls of each helper, odd ranges too (reversed, negative, huge,
    width 0, fuzz of 0, zero dice and zero-sided dice), give stock's values
    and draw number_mm as often as stock does. None of them raises."""
    rows = _oracle_rows(c_oracle, seed)
    assert len(rows) == len(_CASES)
    for (name, case), (want, want_calls) in zip(_CASES, rows):
        stock_rng.srandom(seed)
        before = stock_rng.calls
        got = [case() for _ in range(500)]
        assert got == want, name
        assert stock_rng.calls - before == want_calls, name


# --- No game roll bypasses the stock generator ------------------------------
#
# No module under src/rom24 or src/packs may import Python's random, with
# two exceptions:
# - auth.py makes TOTP secrets with random.SystemRandom, which must stay a
#   real secret source;
# - comm.py's init_descriptor picks the connection greeting art with
#   random.choice(merc.greeting_list). That is port design: stock has one
#   greeting and draws nothing.
# In those two files, every other use of the module is flagged. The scan
# matches the enclosing function and the call, not just the name.

_EXEMPT = {
    # rel path: {(attribute, enclosing function or None, call argument or None)}
    "rom24/auth.py": {("SystemRandom", None, None)},
    "rom24/comm.py": {("choice", "init_descriptor", "merc.greeting_list")},
}


def _is_random_module(name):
    return name == "random" or name.startswith("random.")


def _random_uses(source, rel):
    """Every way the source of the file at rel (relative to src/) reaches
    Python's random module: each import of it, each dynamic import, each
    reach through another module that imported it (`from rom24.comm
    import random`, `comm.random.randint(...)`), and, in the two exempt
    files, each use of the module name that is not the one allowed there.
    Returns "line: what" strings."""
    tree = ast.parse(source)
    parents = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            parents[child] = node

    def enclosing_function(node):
        while node in parents:
            node = parents[node]
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                return node.name
        return None

    allowed = _EXEMPT.get(rel)
    found = []
    bound = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if not _is_random_module(alias.name):
                    continue
                bound.add(alias.asname or alias.name.split(".")[0])
                if allowed is None or alias.name != "random" or alias.asname not in (None, "random"):
                    found.append("%d: import %s" % (node.lineno, ast.unparse(alias)))
        elif isinstance(node, ast.ImportFrom):
            if node.module and _is_random_module(node.module):
                found.append("%d: %s" % (node.lineno, ast.unparse(node)))
            elif any(alias.name == "random" for alias in node.names):
                # random, taken from a module that imported it
                found.append("%d: %s" % (node.lineno, ast.unparse(node)))
        elif isinstance(node, ast.Attribute):
            owner = node.value
            if isinstance(owner, ast.Attribute) and owner.attr == "random":
                # <module>.random.<attr>: random through a module that
                # imported it
                found.append("%d: %s" % (node.lineno, ast.unparse(node)))
        elif isinstance(node, ast.Call):
            func = node.func
            name = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
            first = node.args[0] if node.args else None
            if (
                name in ("__import__", "import_module")
                and isinstance(first, ast.Constant)
                and isinstance(first.value, str)
                and _is_random_module(first.value)
            ):
                found.append("%d: %s" % (node.lineno, ast.unparse(node)))
    if allowed is None:
        return found
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Name) and node.id in bound and isinstance(node.ctx, ast.Load)):
            continue
        attr = parents.get(node)
        if not (isinstance(attr, ast.Attribute) and attr.value is node):
            found.append("%d: %s used bare" % (node.lineno, node.id))
            continue
        call = parents.get(attr)
        argument = None
        if isinstance(call, ast.Call) and call.func is attr and len(call.args) == 1 and not call.keywords:
            argument = ast.unparse(call.args[0])
        function = enclosing_function(node)
        ok = any(
            attr.attr == want_attr
            and want_function in (None, function)
            and want_argument in (None, argument)
            and (want_argument is None or isinstance(call, ast.Call))
            for want_attr, want_function, want_argument in allowed
        )
        if not ok:
            found.append("%d: %s" % (node.lineno, ast.unparse(attr)))
    return found


def test_no_direct_random_module_draws_in_game_code():
    src = ROOT / "src"
    offenders = []
    for tree in ("rom24", "packs"):
        for path in sorted((src / tree).rglob("*.py")):
            rel = path.relative_to(src).as_posix()
            for use in _random_uses(path.read_text(), rel):
                offenders.append("%s:%s" % (rel, use))
    assert offenders == []


_GREETING = "def init_descriptor(d):\n    greeting = random.choice(merc.greeting_list)\n"


@pytest.mark.parametrize(
    "rel, source",
    [
        ("rom24/fight.py", "import random\nrandom.randint(1, 2)\n"),
        ("rom24/fight.py", "import random\nrandom.randrange(6)\n"),
        ("rom24/fight.py", "import random\nrandom.shuffle([1, 2])\n"),
        ("rom24/fight.py", "import random\nrandom.sample([1, 2], 1)\n"),
        ("rom24/fight.py", "import random\nrandom.choices([1, 2])\n"),
        ("rom24/fight.py", "import random\nrandom.uniform(0, 1)\n"),
        ("rom24/fight.py", "import random as rnd\nrnd.randint(1, 2)\n"),
        ("rom24/fight.py", "from random import *\nrandint(1, 2)\n"),
        ("rom24/fight.py", "from random import randrange\nrandrange(3)\n"),
        ("rom24/fight.py", "import random\nrandom.Random().randint(1, 2)\n"),
        ("rom24/fight.py", "rng = __import__('random')\n"),
        ("packs/core/commands/do_x.py", "import importlib\nrng = importlib.import_module('random')\n"),
        ("packs/core/commands/do_x.py", "def do_x(ctx):\n    import random\n    random.random()\n"),
        ("rom24/comm.py", "import random\nrandom.randint(1, 2)\n"),
        ("rom24/comm.py", "import random\ndef other():\n    return random.choice(merc.greeting_list)\n"),
        ("rom24/comm.py", "import random\ndef init_descriptor(d):\n    return random.choice(d.options)\n"),
        ("rom24/comm.py", "import random\ndef init_descriptor(d):\n    pick = random.choice\n"),
        ("rom24/comm.py", "import random\ndef init_descriptor(d):\n    random.shuffle(merc.greeting_list)\n"),
        ("rom24/comm.py", "import random as rnd\n" + _GREETING.replace("random.", "rnd.")),
        ("rom24/comm.py", "import random\nrng = random\n"),
        ("rom24/comm.py", "import random\nrandom.SystemRandom().random()\n"),
        ("rom24/auth.py", "import random\nrandom.random()\n"),
        ("rom24/auth.py", "import random\nrandom.Random(7)\n"),
        ("rom24/auth.py", "from random import SystemRandom\n"),
        # A reach through another module that imported it
        ("rom24/fight.py", "from rom24 import comm\ncomm.random.randint(1, 2)\n"),
        ("rom24/fight.py", "from rom24.comm import random\nrandom.randint(1, 2)\n"),
        ("rom24/fight.py", "from rom24.comm import random as r\nr.random()\n"),
        ("rom24/fight.py", "from .comm import random\nrandom.choice([1])\n"),
        ("rom24/fight.py", "import rom24.comm\nrom24.comm.random.random()\n"),
        ("rom24/fight.py", "from rom24 import comm\npick = comm.random.choice\n"),
        ("packs/core/commands/do_x.py", "from rom24 import auth\nauth.random.SystemRandom()\n"),
    ],
)
def test_the_scan_flags_every_way_to_draw_from_random(rel, source):
    assert _random_uses(source, rel) != []


@pytest.mark.parametrize(
    "rel, source",
    [
        ("rom24/comm.py", "import random\n" + _GREETING),
        ("rom24/auth.py", "import random\ndef make(rng=random.SystemRandom()):\n    pass\n"),
        ("rom24/fight.py", "from rom24 import stock_rng\nstock_rng.random()\n"),
    ],
)
def test_the_scan_allows_only_the_two_exempt_uses(rel, source):
    assert _random_uses(source, rel) == []


# --- Odd arguments raise before they draw ----------------------------------
#
# Stock's helpers take C ints, so a float cannot reach them. Python's
# random.randint raised TypeError on a float bound, and boundary reported
# it. The stock-shaped helpers must keep raising, before any draw, or a
# float would quietly give a float roll (or a wrong one). bool is an int in
# Python, and C's bool is an int too, so a bool is allowed.


@pytest.mark.parametrize("a, b", [(1, 2.5), (1.0, 5), (0.0, 0), (2.0, 1), (1, None), ("1", 5)])
def test_number_range_rejects_a_bound_that_is_not_an_int(a, b):
    before = stock_rng.calls
    with pytest.raises(TypeError):
        game_utils.number_range(a, b)
    assert stock_rng.calls == before


@pytest.mark.parametrize(
    "name, args",
    [
        ("dice", (2, 6.0)),
        ("dice", (1.5, 1)),
        ("dice", (2.0, 0)),
        ("dice", (0.0, 6)),
        ("number_fuzzy", (2.0,)),
        ("number_bits", (2.0,)),
    ],
)
def test_the_helpers_reject_an_argument_that_is_not_an_int(name, args):
    before = stock_rng.calls
    with pytest.raises(TypeError):
        getattr(game_utils, name)(*args)
    assert stock_rng.calls == before


def test_a_bool_is_an_int_to_the_helpers():
    stock_rng.srandom(3)
    assert game_utils.number_range(False, True) in (0, 1)
    assert game_utils.dice(True, 6) in range(1, 7)
    assert game_utils.number_fuzzy(True) in (1, 2)
    assert game_utils.number_bits(True) in (0, 1)


# --- Boot seeds the generator, as stock init_mm does ------------------------


def test_boot_seeds_from_time_xor_pid_or_env(monkeypatch):
    """Stock init_mm (db.c 3027-3051) runs `srandom(time(NULL)^getpid())`.
    The harness patch seeds `atoi(ROM_SEED)` instead, and zeroes the call
    counter, only when ROM_HARNESS is set. The port reads PYROM_RNG_SEED
    under PYROM_HARNESS=1 the same way."""
    seeds = []
    monkeypatch.setattr(stock_rng, "srandom", seeds.append)
    monkeypatch.setattr(db.time, "time", lambda: 1_700_000_123.75)
    monkeypatch.setattr(db.os, "getpid", lambda: 4242)
    monkeypatch.setattr(stock_rng, "calls", 17)

    monkeypatch.setenv("PYROM_HARNESS", "1")
    monkeypatch.setenv("PYROM_RNG_SEED", "7")
    db.init_mm()
    assert seeds == [7]
    assert stock_rng.calls == 0

    monkeypatch.delenv("PYROM_RNG_SEED")
    db.init_mm()
    assert seeds == [7, 1_700_000_123 ^ 4242]

    # Like ROM_SEED, the seed means nothing without the harness switch.
    monkeypatch.delenv("PYROM_HARNESS")
    monkeypatch.setenv("PYROM_RNG_SEED", "7")
    db.init_mm()
    assert seeds == [7, 1_700_000_123 ^ 4242, 1_700_000_123 ^ 4242]


def test_boot_db_seeds_before_the_first_roll(monkeypatch):
    """Stock boot_db calls init_mm (db.c 249-254) before the time and
    weather setup draws number_range (280-282). The port's boot_db must
    seed first too, or its first roll comes from the old stream."""
    order = []
    monkeypatch.setattr(db, "init_mm", lambda: order.append("init_mm"))
    monkeypatch.setattr(db, "init_time", lambda: order.append("init_time"))
    for name in ("init_instance", "fix_exits", "area_update"):
        monkeypatch.setattr(db, name, lambda name=name: order.append(name))
    monkeypatch.setattr(db.read, "read_tables", lambda: order.append("read_tables"))
    monkeypatch.setattr(db.area_loader_json, "load_areas_json", lambda: order.append("areas"))
    monkeypatch.setattr(db.object_creator, "setup_exits", lambda: None)
    monkeypatch.setattr(db.notes, "load_notes", lambda: None)
    monkeypatch.setattr(db.ban, "load_bans", lambda: None)
    monkeypatch.setattr(db.music, "load_songs", lambda: None)
    monkeypatch.setattr(db.update, "instance_number_save", lambda: None)

    db.boot_db()

    assert order[:2] == ["init_mm", "init_time"]


def test_boot_time_and_weather_read_the_game_clock(monkeypatch):
    """Stock boot_db sets time_info from current_time (db.c 262-269), the
    clock main() stamped before boot (the harness's ROM_EPOCH under the
    virtual clock). The port read the wall clock with time.time(), so a
    virtual epoch could not set the boot hour."""
    from rom24 import handler_game, merc

    monkeypatch.setattr(handler_game, "time_info", handler_game.time_info_data())
    monkeypatch.setattr(handler_game, "weather_info", handler_game.weather_data())
    monkeypatch.setattr(db.time, "time", lambda: pytest.fail("init_time read the wall clock"))
    # A game hour is PULSE_TICK / PULSE_PER_SECOND = 60 seconds.
    hours = 24 * 35 * 17 * 3 + 24 * 35 * 2 + 24 * 4 + 7
    monkeypatch.setattr(merc, "current_time", 650336715 + 60 * hours + 59)

    db.init_time()

    info = handler_game.time_info
    assert (info.year, info.month, info.day, info.hour) == (3, 2, 4, 7)
    assert handler_game.weather_info.sunlight == merc.SUN_LIGHT
