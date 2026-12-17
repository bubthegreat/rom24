"""do_drink (stock act_obj.c 1135-1254) against fountains and drink containers.

The port keeps a liquid as its liq_table NAME in value[2] ("water"), and
liq_table rows are liq_type(name, color, proof, full, thirst, food, ssize).
Stock indexes liq_table by number and reads liq_affect[4] (the serving
size, ssize). The port compared the name with 0 (TypeError on a fountain)
and read a liq_affect field that does not exist (AttributeError on a drink
container), so every drink crashed.
"""

from helpers import _room, make_pc, run, spawn_item

from rom24 import const, instance, merc

ROOM = 3008
FOUNTAIN = 3135  # "fountain water": value [0, 0, 'water', 0, 0]
ALE = 649  # "ale quart": value [32, 32, 'ale', 0, 0]


def _gone(*chars):
    for ch in chars:
        if ch is not None and ch.instance_id in instance.characters:
            ch.extract(True)


def _extract(*items):
    for item in items:
        if item is not None and item.instance_id in instance.items:
            item.extract()


def _thirsty(name):
    pc = make_pc(name=name, room_vnum=ROOM, level=10)
    pc.condition[merc.COND_THIRST] = 0
    pc.condition[merc.COND_FULL] = 0
    pc.condition[merc.COND_DRUNK] = 0
    return pc


def test_drink_from_a_fountain(discord, booted_world):
    """Stock: amount = liq_affect[4] * 3 (water: ssize 16, so 48); thirst
    gains amount * thirst / 10 = 48 * 10 / 10 = 48 (capped at 48). A fountain
    (value[0] == 0) never runs dry."""
    pc = _thirsty("Fountaindrinker")
    fountain = spawn_item(FOUNTAIN, _room(ROOM))
    water = const.liq_table["water"]
    try:
        out = run(pc, "drink fountain")
        assert "You drink water from" in out, out
        assert pc.condition[merc.COND_THIRST] == min(48, water.ssize * 3 * water.thirst // 10)
        assert fountain.value[1] == 0
        # No argument: stock drinks from the first fountain in the room.
        out = run(pc, "drink")
        assert "You drink water from" in out, out
        assert discord.drain() == []
    finally:
        _extract(fountain)
        _gone(pc)


def test_drink_from_a_drink_container(discord, booted_world):
    """Stock: amount = UMIN(liq_affect[4], value[1]); value[1] -= amount
    because value[0] > 0. Ale: ssize 12, so a 32-unit quart drops to 20."""
    pc = _thirsty("Aledrinker")
    quart = spawn_item(ALE, pc)
    ale = const.liq_table["ale"]
    try:
        out = run(pc, "drink quart")
        assert "You drink ale from" in out, out
        assert quart.value[1] == 32 - min(ale.ssize, 32)
        assert pc.condition[merc.COND_THIRST] == min(48, ale.ssize * ale.thirst // 10)
        assert discord.drain() == []
    finally:
        _extract(quart)
        _gone(pc)
