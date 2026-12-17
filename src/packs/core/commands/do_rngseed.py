"""rngseed <n>: a differential-harness command (parity wave 4 Task 7).

The stock harness patch (tools/stock_c/patches/0002-harness.patch, db.c
do_rngseed) runs `one_argument(argument, arg); srandom(atoi(arg));
rng_calls = 0;`. It prints nothing: only the prompt follows. It exists
only when ROM_HARNESS is set; this one only under PYROM_HARNESS=1
(settings.harness_on). Level 60 (ML), POS_DEAD, LOG_NORMAL, shown. It is
not in command_order.json, so it ranks after every stock command and no
stock abbreviation changes (tools/stock_c/README.md "Harness commands").
"""

from __future__ import annotations

import logging

from rom24 import api, game_utils, merc, settings, stock_rng

logger = logging.getLogger(__name__)


def do_rngseed(ctx: api.CommandCtx) -> None:
    """Stock db.c do_rngseed: seed the random number generator with a number and reset its call count. A
    test aid.
    """
    _, arg = game_utils.read_word(ctx.arg)
    stock_rng.srandom(game_utils.atoi(arg))
    stock_rng.calls = 0


if settings.harness_on():
    api.register("rngseed", do_rngseed, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_NORMAL, show=1)
