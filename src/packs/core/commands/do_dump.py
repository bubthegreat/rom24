from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import mem_report
from rom24 import api


def do_dump(ctx: api.CommandCtx) -> None:
    """Stock db.c do_dump (2790-2931): write mem.dmp (the data structure
    counts), mob.dmp and obj.dmp (each index's live count, and its kills
    or its resets) in the current directory, and say nothing. The file
    names are fixed, as in stock."""
    for filename, lines in (
        ("mem.dmp", mem_report.dump_lines()),
        ("mob.dmp", mem_report.mob_analysis()),
        ("obj.dmp", mem_report.obj_analysis()),
    ):
        try:
            with open(filename, "w") as fp:
                fp.write("\n".join(lines) + "\n")
        except OSError as exc:
            # A cwd that is not writable: log it rather than raise at the
            # immortal.
            logger.warning("do_dump: could not write %s: %s", filename, exc)


api.register("dump", do_dump, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=0)
