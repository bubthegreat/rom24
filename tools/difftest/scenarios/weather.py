"""Weather, the clock and the long area ages (parity wave 4, Task 17).

Stock update.c weather_update (467-600) runs once a tick (PULSE_TICK,
240 passes): the hour messages at 5, 6, 19 and 20, then the pressure
step (518-521: months 9 to 16 pull the pressure toward 985, the others
toward 1015) and one sky change at most ("It starts to rain." 551,
"Lightning flashes in the sky." 565). db.c boot_db (259-288) sets the
clock from the epoch and the first sky from the first draw after the
seed. db.c area_update (1172-1206) resets an empty area only once its
age reaches 31 (PULSE_AREA, 480 passes, per age step).

The run boots three times. The first boot only makes the players. Then:

- the wet boot: epoch 1700371340 is game hour 17 of month 9, and seed 7
  gives a boot pressure of 970 (lightning). Stormy, a level-1 mortal,
  and the imp stand in Market Square (3014, outdoors). At least 64
  ticks run (more, up to 160, until stock has shown both "It starts to
  rain." and "Lightning flashes in the sky."), each followed by an
  rngcheck and `weather`: the hour 19 and 20 messages, the sky changes,
  and (with the imp on wiznet resets) the resets of the empty areas at
  age 31. A new seed every 8 ticks. Call lightning (magic.c
  spell_call_lightning 902-946) is cast indoors at the temple first
  ("You must be out of doors.", 910), then once the sky is bad, at a
  beggar loaded into the square ("Mota's lightning strikes your foes!",
  922);
- the dry boot: epoch 1700774540 is game hour 17 of month 0, and seed 4
  gives 1033 (cloudless). Call lightning under a clear sky ("You need
  bad weather.", 916), then ticks until the sky is getting cloudy (at
  most 40).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Session

SEED = 171000
IMP = "Harnessimp"
STORMY = "Stormy"
WET_EPOCH = 1700371340  # hour 17, day 0, month 9
WET_SEED = 7  # boot mmhg 960 + number_range(1, 50) = 970: lightning
DRY_EPOCH = WET_EPOCH + 8 * 35 * 24 * 60  # hour 17, day 0, month 0 of the next year
DRY_SEED = 4  # boot mmhg 960 + number_range(1, 80) = 1033: cloudless
TICK = 240  # PULSE_TICK (merc.h 147)
RESEED_TICKS = 8  # a new seed every 8 ticks (Diff Protocol step 1)
WET_TICKS = 64  # past 31 area ages (31 * 480 passes = 62 ticks)
WET_CAP = 160  # more ticks, until stock has shown each change below
WET_CHANGES = ("It starts to rain.", "Lightning flashes in the sky.")  # update.c 533, 541
DRY_TICKS = 40
SQUARE = 3014  # Market Square: flags 0, outdoors
TEMPLE = 3001  # The Temple of Mota: indoors (D)
BEGGAR = 3065  # midgaard "the beggar"
BAD_SKY = ("The sky is rainy", "The sky is lit by flashes of lightning")


def _stock_text(step: StepRecord, who: str) -> str:
    return step.outputs.get(who, {}).get("stock", "")


def _arrive(s: Session) -> None:
    """Both players to the square; the imp hears the resets and ticks."""
    s.login(IMP, imp=True)
    s.login(STORMY)
    for who in (IMP, STORMY):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "transfer %s %d" % (STORMY, SQUARE))
    s.cmd(IMP, "goto %d" % SQUARE)
    for line in ("wiznet on", "wiznet resets", "wiznet ticks"):
        s.cmd(IMP, line)


def _cast_lightning(s: Session) -> None:
    """At a beggar, alone in the square: a purge first, so the bolt
    starts no fight with a passing cityguard."""
    s.cmd(IMP, "purge")
    s.cmd(IMP, "load mob %d" % BEGGAR)
    s.cmd(IMP, "cast 'call lightning'")
    s.wait_out(IMP)
    s.cmd(IMP, "look")
    s.rngcheck()


def _tick(s: Session, n: int) -> tuple[str, str]:
    """One tick, then the sky. Returns stock's text of the tick (its
    weather_update lines) and of `weather`."""
    tick = s.step(TICK)
    s.rngcheck()
    weather = s.cmd(STORMY, "weather")
    if n % 4 == 0:
        s.cmd(STORMY, "time")
    return _stock_text(tick, STORMY), _stock_text(weather, STORMY)


def wet_boot(s: Session) -> None:
    """Boot at a wet hour with a seed that gives low pressure, then run ticks until both the rain and the lightning
    messages are seen. Cast call lightning in bad weather."""
    s.restart(epoch=WET_EPOCH, seed=WET_SEED)
    _arrive(s)
    s.seed(SEED + 1)
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "time")
    s.cmd(STORMY, "weather")
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.cmd(IMP, "cast 'call lightning'")
    s.wait_out(IMP)
    s.cmd(IMP, "goto %d" % SQUARE)
    s.rngcheck()
    cast = False
    seen = set()
    n = 0
    while n < WET_TICKS or (seen != set(WET_CHANGES) and n < WET_CAP):
        n += 1
        if n % RESEED_TICKS == 0:
            s.seed(SEED + 10 + n)
        changes, sky = _tick(s, n)
        seen.update(text for text in WET_CHANGES if text in changes)
        if not cast and any(text in sky for text in BAD_SKY):
            _cast_lightning(s)
            cast = True
    s.cmd(IMP, "time")
    s.rngcheck()


def dry_boot(s: Session) -> None:
    """Boot with a dry sky: call lightning is refused. Run ticks until "The sky is getting cloudy." shows."""
    s.restart(epoch=DRY_EPOCH, seed=DRY_SEED)
    _arrive(s)
    s.seed(SEED + 2)
    s.cmd(STORMY, "weather")
    _cast_lightning(s)  # a clear sky: "You need bad weather."
    for n in range(1, DRY_TICKS + 1):
        if n % RESEED_TICKS == 0:
            s.seed(SEED + 100 + n)
        changes, _ = _tick(s, n)
        if "The sky is getting cloudy." in changes:
            break
    s.rngcheck()


def steps(s: Session) -> None:
    """Make the players, then reboot twice: first into the wet boot, then into the dry boot."""
    s.make_imp(IMP)
    s.login(STORMY)
    s.final(IMP, "reboot")
    wet_boot(s)
    s.final(IMP, "reboot")
    dry_boot(s)
