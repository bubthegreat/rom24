"""fight.dam_message logs the bad dt it got.

Stock fight.c dam_message (2029-2034) logs `bug( "Dam_message: bad dt %d.",
dt )` for a dt that is neither a skill nor an attack type, then names the
attack attack_table[0].name. The port's logger.warning passed no argument
for the %d, so the log line read "bad dt %d." with no number (found in
wave 7 Task 12).
"""

import pytest
from helpers import _room, make_pc, spawn_mob

from rom24 import fight, instance, merc

pytestmark = pytest.mark.usefixtures("booted_world")


def test_a_bad_dt_is_logged_with_its_value(caplog):
    pc = make_pc("Dtlogger")
    mob = spawn_mob(merc.MOB_VNUM_FIDO, _room(merc.ROOM_VNUM_SCHOOL))
    try:
        with caplog.at_level("WARNING", logger="rom24.fight"):
            fight.dam_message(pc, mob, 5, merc.TYPE_UNDEFINED, False)
        assert "BUG: Dam_message: bad dt -1." in caplog.messages
    finally:
        mob.extract(True)
        pc.in_room.get(pc)
        instance.characters.pop(pc.instance_id, None)
