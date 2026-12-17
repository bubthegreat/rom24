"""rngstat: a differential-harness command (parity wave 4 Task 7).

The stock harness patch (tools/stock_c/patches/0002-harness.patch, db.c
do_rngstat) prints `RNG calls: %ld\\n\\r`: the number of number_mm() calls
since the last seed (PYROM_RNG_SEED at boot, or the last rngseed). Here
that is stock_rng.calls, which game_utils.number_mm counts. It exists
only under PYROM_HARNESS=1 (settings.harness_on). Level 60 (ML),
POS_DEAD, LOG_NORMAL, shown, ranked after every stock command
(tools/stock_c/README.md "Harness commands").
"""

from __future__ import annotations

import logging

from rom24 import api, merc, settings, stock_rng

logger = logging.getLogger(__name__)


def do_rngstat(ctx: api.CommandCtx) -> None:
    """Show how many random numbers the stock-compatible generator has made. Used to compare against stock C."""
    ctx.ch.send("RNG calls: %d\n" % stock_rng.calls)


if settings.harness_on():
    api.register("rngstat", do_rngstat, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_NORMAL, show=1)
