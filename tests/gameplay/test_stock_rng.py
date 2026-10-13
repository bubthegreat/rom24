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
_CASES = [
    ("number_range(-5, 5)", lambda: game_utils.number_range(-5, 5)),
    ("number_range(1, 100)", lambda: game_utils.number_range(1, 100)),
    ("number_range(10, 3)", lambda: game_utils.number_range(10, 3)),
    ("number_range(0, 0)", lambda: game_utils.number_range(0, 0)),
    ("number_range(0, 100000000)", lambda: game_utils.number_range(0, 100000000)),
    ("number_range(-1000000, 1000000)", lambda: game_utils.number_range(-1000000, 1000000)),
    ("number_percent()", lambda: game_utils.number_percent()),
    ("number_door()", lambda: game_utils.number_door()),
] + [
    ("number_bits(%d)" % w, (lambda w=w: game_utils.number_bits(w))) for w in range(7)
] + [
    ("number_fuzzy(%d)" % n, (lambda n=n: game_utils.number_fuzzy(n))) for n in range(4)
] + [
    ("dice(3, 6)", lambda: game_utils.dice(3, 6)),
    ("dice(0, 6)", lambda: game_utils.dice(0, 6)),
    ("dice(3, 0)", lambda: game_utils.dice(3, 0)),
    ("dice(3, 1)", lambda: game_utils.dice(3, 1)),
]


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
    out = subprocess.run(
        [str(binary), str(seed), str(len(_CASES))], check=True, capture_output=True, text=True
    ).stdout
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

_BANNED = {"randint", "getrandbits", "choice", "random"}
# auth.py makes TOTP secrets with random.SystemRandom, which must stay a
# real secret source. comm.py's greeting choice is port design (the
# connection greeting art); stock has one greeting and draws nothing.
_ALLOWED = {("rom24/auth.py", None), ("rom24/comm.py", "choice")}


def _module_draws(path):
    """Each `random.<name>(...)` call and each `from random import <name>`
    in the file at path, as (line, name)."""
    tree = ast.parse(path.read_text(), filename=str(path))
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            owner = node.func.value
            owner_name = owner.id if isinstance(owner, ast.Name) else getattr(owner, "attr", None)
            if owner_name == "random" and node.func.attr in _BANNED:
                found.append((node.lineno, node.func.attr))
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            for alias in node.names:
                if alias.name in _BANNED:
                    found.append((node.lineno, alias.name))
    return found


def test_no_direct_random_module_draws_in_game_code():
    src = ROOT / "src"
    offenders = []
    for tree in ("rom24", "packs"):
        for path in sorted((src / tree).rglob("*.py")):
            rel = path.relative_to(src).as_posix()
            for line, name in _module_draws(path):
                if (rel, None) in _ALLOWED or (rel, name) in _ALLOWED:
                    continue
                offenders.append("%s:%d random.%s" % (rel, line, name))
    assert offenders == []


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
