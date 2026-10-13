"""Wave 3, Task 15: 200 game-loop pulses in a busy room.

update.c, effects.c and special.c own no commands, so this is the audit's
fuzz step: 200 comm.game_pulse() passes (wave 4 Task 1: the input pass
with its wait and daze countdown, update_handler, then the output pass,
as the live loop runs them) over a room full of players,
aggressive mobs and a mob for every spec_fun in special.spec_table, with
fights already going, wounds, poison, plague, a light burning down, an
idler about to drop into the void, a link-dead idler about to be quit, and
objects that decay, spill and wear off. Every subsystem runs inside its
boundary.guard, so a crash anywhere reaches discord. The test asserts
discord stays empty, and that each of these ran at least once: every
spec_fun, aggr_update's attack (its multi_hit, update.c 1067), and every
effects.c function (acid, cold, fire, poison and shock, from the breaths).

Every mob is a cityguard body with no spec_fun of its own, no assist
flags and no mob group (`_plain`), so it joins a fight only through its
own code: the aggressive mobs only through aggr_update, the spec mobs only
through their spec_fun. Each breather starts in a fight with its own
sparring partner, who carries one object of each kind effects.c handles.

The pulse counters are pinned so mobile_update, violence_update and the
music fire on the first pulse, the area update once (pulse 50), and the
tick (weather, char_update, obj_update) on the first pulse and then every
25 pulses: PULSE_TICK is cut from 240 to 25 so 200 pulses hold 8 ticks
instead of none or one. The RNG is seeded, so the run is the same every
time. The breathers' 1-in-8 breath roll is pinned to a hit, so every
effects.c function runs whatever the seed.

The tick walks char_list. Only this test's characters are on it (a lookup
by id still finds any character), so no boot mob acts. The areas are aged
so only the Limbo area resets (it has nothing to reset). The world is
booted once per session, so the test also checks that the tick left the
boot world alone: no boot character moved, vanished, or changed its gold,
silver or affects, and every boot object is still where it was. Area
resets would be legitimate changes; none are due here.
"""
import functools
import sys

import pytest

from helpers import _room, make_pc, spawn_item, spawn_mob, tick_only
from rom24 import (
    comm,
    effects,
    fight,
    game_utils,
    handler_game,
    hotfix,
    instance,
    merc,
    nanny,
    special,
    stock_rng,
    update,
)
from rom24.miniboa.telnet import TelnetClient

ROOM = 1  # The Void (Limbo area): no exits, city sector, not safe
BASE_MOB = 3068  # the cityguard, used as a plain body for each spec_fun
TROLL = 2101  # a troll gang member (index group GROUP_VNUM_TROLLS)
OGRE = 2102  # an ogre gang member (index group GROUP_VNUM_OGRES)
WIZARD = 3000  # the wizard: a shopkeeper with a random prog
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
BREAD = 3011
TORCH = 3030
BAG = 3032
POTION = 3041
FOUNTAIN = 3135
TRASH = 614
WHISTLE = merc.OBJ_VNUM_WHISTLE
PULSES = 200
# What a sparring partner carries for the breaths to burn, freeze, etch,
# shock and poison (effects.c's item cases): pill, clothing, armor,
# jewelry, potion, wand, scroll, staff, food, a drink and a chest.
GEAR = (100, 101, 102, 104, 105, 106, 312, 1372, BREAD, 3138, 667)
EFFECTS = ("acid_effect", "cold_effect", "fire_effect", "poison_effect", "shock_effect")
AGGR_ATTACK = "aggr_update multi_hit"

# Levels keep each caster's list away from teleport (spec_cast_mage needs
# 8, spec_cast_undead 21), so no one leaves the room for a random one.
SPEC_LEVELS = {
    "spec_cast_mage": 7,
    "spec_cast_undead": 20,
    "spec_cast_cleric": 16,
    "spec_nasty": 3,
    "spec_thief": 20,
    "spec_poison": 20,
}
# Fights that are already going when the tick starts: (spec, opponent).
# Each breather gets its own sparring partner, since dragon() (special.c
# 389) only picks someone whose fighting is the breather.
FIGHTS = {
    "spec_breath_any": "partner",
    "spec_breath_acid": "partner",
    "spec_breath_fire": "partner",
    "spec_breath_frost": "partner",
    "spec_breath_gas": "partner",
    "spec_breath_lightning": "partner",
    "spec_cast_cleric": "spec_cast_judge",
    "spec_cast_mage": "spec_cast_undead",
    "spec_poison": "pc",
}


def _counted(fn, ran):
    @functools.wraps(fn)
    def counted(*args):
        ran.add(fn.__name__)
        return fn(*args)

    return counted


class _AggrCountingFight:
    """update.py's view of fight.py. update.py calls fight.multi_hit only in
    aggr_update (update.c 1067), so counting it here counts the aggressive
    attacks and nothing else. Every other name is fight.py's own."""

    def __init__(self, ran):
        self._ran = ran

    def __getattr__(self, name):
        return getattr(fight, name)

    def multi_hit(self, ch, victim, dt):
        self._ran.add(AGGR_ATTACK)
        return fight.multi_hit(ch, victim, dt)


def _plain(room, level):
    """A cityguard body with no spec_fun, no assist flags and no mob group,
    so it joins a fight only when its own code (or a blow) starts one."""
    mob = spawn_mob(BASE_MOB, room, level=level)
    mob.spec_fun = None
    mob.off_flags.rem_bit(merc.ASSIST_VNUM | merc.ASSIST_GUARD)
    mob.group = 0
    return mob


class _TakesAll:
    """A socket stand-in that takes every byte the output pass writes."""

    def __init__(self, fileno):
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        return len(data)

    def close(self):
        pass


def _playing(pc):
    """Put pc on a real TelnetClient in CON_PLAYING, wired the way login
    wires it, so the input and output passes run for it: its output goes
    through write_to_buffer, and process_output sends it with the prompt
    (and the battle prompt in a fight). The socket number stays the
    stand-in's (0), so the autosave turn is the same."""
    d = TelnetClient(_TakesAll(pc.desc.fileno), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    return d


def _fight(a, b):
    a.fighting, b.fighting = b, a
    a.position = b.position = merc.POS_FIGHTING


def _af(**fields):
    paf = handler_game.AFFECT_DATA()
    paf.where = merc.TO_AFFECTS
    paf.level = 20
    paf.duration = 3
    paf.location = merc.APPLY_NONE
    paf.modifier = 0
    paf.bitvector = 0
    for k, v in fields.items():
        setattr(paf, k, v)
    return paf


def _populate(room, ran):
    """Fill the room. Returns (characters, objects), oldest first."""
    chars, items = [], []

    pc = make_pc(name="Fuzztickpc", level=5, room_vnum=ROOM)
    mage = make_pc(name="Fuzztickmage", guild="mage", level=15, room_vnum=ROOM)
    imm = make_pc(name="Fuzztickimm", level=60, room_vnum=ROOM)
    idler = make_pc(name="Fuzztickidle", level=10, room_vnum=ROOM)
    quitter = make_pc(name="Fuzztickquit", level=10, room_vnum=ROOM)
    dying = make_pc(name="Fuzztickdying", level=10, room_vnum=ROOM)
    killer = make_pc(name="Fuzztickkiller", level=8, room_vnum=ROOM)
    thief = make_pc(name="Fuzztickthief", level=8, room_vnum=ROOM)
    pcs = [pc, mage, imm, idler, quitter, dying, killer, thief]
    chars += pcs

    mage.affect_add(_af(type="poison", bitvector=merc.AFF_POISON, location=merc.APPLY_STR, modifier=-1))
    mage.affect_add(_af(type="bless", duration=1, location=merc.APPLY_HITROLL, modifier=1))
    mage.affect_add(_af(type="bless", duration=1, location=merc.APPLY_SAVES, modifier=-1))
    mage.condition[merc.COND_HUNGER] = 1
    mage.condition[merc.COND_THIRST] = 1
    mage.condition[merc.COND_DRUNK] = 1
    idler.timer = 11
    idler.affect_add(_af(type="giant strength", duration=-1, location=merc.APPLY_STR, modifier=1))
    trusted = make_pc(name="Fuzzticktrust", level=10, room_vnum=ROOM)
    trusted.trust = 60  # mortal level, immortal trust: IS_IMMORTAL clears the timer
    trusted.timer = 20
    pcs.append(trusted)
    chars.append(trusted)
    quitter.timer = 31
    quitter.desc = None  # link-dead: do_quit closes no socket
    dying.position, dying.hit = merc.POS_MORTAL, -7
    killer.act.set_bit(merc.PLR_KILLER)
    thief.act.set_bit(merc.PLR_THIEF)
    for p in pcs:
        p.gold, p.silver = 100, 500
        if p is not dying:
            p.max_hit = p.hit = 3000  # last long enough to meet every spec

    torch = spawn_item(TORCH, mage)
    torch.value[2] = 3
    mage.equip(torch, to_loc="light")
    # The immortal is never attacked, so what it holds is still held when it
    # decays: a floating bag spills to the room, a carried PC corpse to the
    # immortal, and a carried sword's last bless affect tells only it.
    float_bag = spawn_item(BAG, imm)
    float_bag.flags.float = True
    imm.equip(float_bag, to_loc="float")
    float_bag.timer = 2
    carried_corpse = spawn_item(merc.OBJ_VNUM_CORPSE_PC, imm)
    carried_corpse.short_descr = "the corpse of Somebody"
    carried_corpse.timer = 3
    carried_sword = spawn_item(SWORD, imm)
    carried_sword.affected.insert(0, _af(where=merc.TO_OBJECT, type="bless", duration=1))
    items += [torch, float_bag, spawn_item(SWORD, float_bag), carried_corpse]
    items += [spawn_item(SWORD, carried_corpse), carried_sword]
    loaf = spawn_item(BREAD, pc)
    loaf.timer = 2
    items.append(loaf)

    mobs = {}
    # No spec_fun (the cityguard's spec_guard starts fights on its own) and
    # no assist flags (check_assist in violence_update would pull them into
    # a fight before aggr_update's turn): these attack only through
    # aggr_update (update.c 1033-1068).
    for _ in range(2):
        guard = _plain(room, 12)
        guard.act.set_bit(merc.ACT_AGGRESSIVE)
        chars.append(guard)
    wimp = _plain(room, 12)
    wimp.act.set_bit(merc.ACT_AGGRESSIVE | merc.ACT_WIMPY)
    chars.append(wimp)
    for name, fn in special.spec_table.items():
        mob = _plain(room, SPEC_LEVELS.get(name, 15))
        mob.name = "fuzz" + name
        mob.spec_fun = _counted(fn, ran)
        mobs[name] = mob
        chars.append(mob)
    for vnum in (TROLL, OGRE):
        mob = spawn_mob(vnum, room, level=6)
        if mob.spec_fun is not None:
            mob.spec_fun = _counted(mob.spec_fun, ran)
        chars.append(mob)
    wizard = spawn_mob(WIZARD, room)
    wizard.gold = wizard.silver = 0  # below its wealth: the shop tops it up
    chars.append(wizard)
    stale = spawn_item(POTION, wizard)
    stale.timer = 1  # a shopkeeper's decaying stock pays it cost/5 silver
    items.append(stale)
    scavenger = spawn_mob(BASE_MOB, room, level=10)
    scavenger.spec_fun = None
    scavenger.act.set_bit(merc.ACT_SCAVENGER)
    chars.append(scavenger)
    sick = spawn_mob(BASE_MOB, room, level=10)
    sick.spec_fun = None
    sick.affect_add(
        _af(type="plague", duration=6, bitvector=merc.AFF_PLAGUE, location=merc.APPLY_STR, modifier=-5)
    )
    chars.append(sick)
    stunned = spawn_mob(BASE_MOB, room, level=10)
    stunned.spec_fun = None
    stunned.position, stunned.hit = merc.POS_STUNNED, 0
    incap = spawn_mob(BASE_MOB, room, level=10)
    incap.spec_fun = None
    incap.position, incap.hit = merc.POS_INCAP, -4
    for _ in range(4):
        homesick = _plain(room, 10)
        homesick.zone = _room(3001).area  # out of its zone: it may wander home
        chars.append(homesick)
    chars += [stunned, incap]
    for mob in chars:
        if mob.is_npc():
            mob.act.set_bit(merc.ACT_SENTINEL)
    wanderer = spawn_mob(BASE_MOB, room, level=10)
    wanderer.spec_fun = None  # not SENTINEL: rolls to wander (the Void has no exits)
    wanderer.act.rem_bit(merc.ACT_SENTINEL)
    chars.append(wanderer)

    whistle = spawn_item(WHISTLE, mobs["spec_patrolman"])
    mobs["spec_patrolman"].equip(whistle, to_loc="neck")
    items.append(whistle)
    by_name = {"pc": pc, "mage": mage, **mobs}
    idle_foe = _plain(room, 10)
    idle_foe.act.set_bit(merc.ACT_SENTINEL)
    chars.append(idle_foe)
    _fight(idler, idle_foe)  # the void stops the idler's fight
    for name, other in FIGHTS.items():
        if other == "partner":
            partner = _plain(room, 10)
            partner.max_hit = partner.hit = 30000  # outlasts the 200 pulses
            partner.act.set_bit(merc.ACT_SENTINEL)
            for vnum in GEAR:
                item = spawn_item(vnum, partner)
                if vnum == 667:  # the chest holds a scroll: dumped when it burns
                    spawn_item(312, item)
            chars.append(partner)
            _fight(mobs[name], partner)
        else:
            _fight(mobs[name], by_name[other])
    _fight(mobs["spec_ogre_member"], killer)  # a fight for the patrolman

    corpse = spawn_item(merc.OBJ_VNUM_CORPSE_NPC, room)
    corpse.timer = 3
    pc_corpse = spawn_item(merc.OBJ_VNUM_CORPSE_PC, room)
    pc_corpse.short_descr = "the corpse of Nobody"  # make_corpse fills the %s
    pc_corpse.timer = 2
    items += [corpse, spawn_item(SWORD, corpse), pc_corpse, spawn_item(SWORD, pc_corpse)]
    for vnum, timer in ((BREAD, 1), (POTION, 2), (FOUNTAIN, 4), (merc.OBJ_VNUM_PORTAL, 3), (TRASH, 0)):
        item = spawn_item(vnum, room)
        item.timer = timer
        items.append(item)
    for vnum in (BAG, SWORD):  # an empty container and a weapon crumble into dust
        item = spawn_item(vnum, room)
        item.timer = 2
        items.append(item)
    empty_float = spawn_item(BAG, idler)
    empty_float.flags.float = True
    idler.equip(empty_float, to_loc="float")
    empty_float.timer = 4  # "$p flickers and vanishes." (the idler is in limbo by then)
    loaf_in_bag = spawn_item(BREAD, room)
    decaying_bag = spawn_item(BAG, room)
    room.get(loaf_in_bag)
    decaying_bag.put(loaf_in_bag)  # an older loaf in a newer bag: gone with it
    decaying_bag.timer = loaf_in_bag.timer = 3
    items += [empty_float, loaf_in_bag, decaying_bag]
    sack = spawn_item(BAG, room)
    bagged_corpse = spawn_item(merc.OBJ_VNUM_CORPSE_PC, sack)
    bagged_corpse.short_descr = "the corpse of Anybody"
    bagged_corpse.timer = 2  # spills into the sack
    items += [sack, bagged_corpse, spawn_item(SWORD, bagged_corpse)]
    blessed = spawn_item(SWORD, room)
    blessed.cost = 500  # worth scavenging
    # Newest first: a permanent bless, then two that end together (only the
    # second tells the room).
    blessed.affected.insert(0, _af(where=merc.TO_OBJECT, type="bless", duration=1))
    blessed.affected.insert(0, _af(where=merc.TO_OBJECT, type="bless", duration=1))
    blessed.affected.insert(0, _af(where=merc.TO_OBJECT, type="bless", duration=-1))
    items.append(blessed)
    return chars, items


def _world():
    """{id: (room id, gold, silver, affect types)} for every character."""
    return {
        cid: (
            ch.in_room.instance_id if ch.in_room is not None else None,
            ch.gold,
            ch.silver,
            sorted(str(paf.type) for paf in ch.affected),
        )
        for cid, ch in instance.characters.items()
    }


def _world_changes(before):
    now = _world()
    return sorted(cid for cid, was in before.items() if now.get(cid) != was)


def _restore_world(before):
    for cid, (room_id, gold, silver, _types) in before.items():
        ch = instance.characters.get(cid)
        if ch is None:
            continue
        ch.gold, ch.silver = gold, silver
        if room_id is None or (ch.in_room is not None and ch.in_room.instance_id == room_id):
            continue
        fight.stop_fighting(ch, True)
        if ch.in_room is not None:
            ch.in_room.get(ch)
        instance.global_instances[room_id].put(ch)


def _objects():
    """{id: holder id} for every object."""
    return {iid: item._environment for iid, item in instance.items.items()}


def _object_changes(before):
    return sorted(
        iid
        for iid, holder in before.items()
        if iid not in instance.items or instance.items[iid]._environment != holder
    )


def _breath_hits(real_bits):
    """game_utils.number_bits while dragon() runs: special.py's own roll,
    `number_bits(3) == 0` (special.c 389, a 1-in-8 chance to breathe on a
    foe), always hits. Every other caller (the breath spells, the effects)
    gets the real draw."""

    def number_bits(width):
        if sys._getframe(1).f_globals is vars(special):
            return 0
        return real_bits(width)

    return number_bits


def _sure_breath(real_dragon):
    """dragon() with its breath roll pinned. Unpinned, each effects.c
    function ran only if its breather won a 1-in-8 roll in one of about
    13 mobile updates, so 4 of 16 other seeds left one effect unrun
    (wave-4 backlog item 41: fire_effect under one salt)."""

    @functools.wraps(real_dragon)
    def dragon(ch, spell_name):
        real_bits = game_utils.number_bits
        game_utils.number_bits = _breath_hits(real_bits)
        try:
            return real_dragon(ch, spell_name)
        finally:
            game_utils.number_bits = real_bits

    return dragon


@pytest.fixture
def pinned_tick(monkeypatch):
    """200 pulses, seeded RNG, and every global the tick moves put back.
    The root conftest seeds the RNG again before the next test."""
    stock_rng.srandom(20261009)
    monkeypatch.setattr(update, "pulse_area", 50)
    monkeypatch.setattr(update, "pulse_music", 1)
    monkeypatch.setattr(update, "pulse_npc", 1)
    monkeypatch.setattr(update, "pulse_violence", 1)
    monkeypatch.setattr(update, "pulse_point", 1)
    monkeypatch.setattr(merc, "PULSE_TICK", 25)
    monkeypatch.setattr(update, "save_number", 29)  # the first tick is fileno 0's turn
    monkeypatch.setattr(hotfix, "poll_files", lambda: None)
    for info in (handler_game.time_info, handler_game.weather_info):
        for field, value in vars(info).items():
            monkeypatch.setattr(info, field, value)
    monkeypatch.setattr(handler_game.time_info, "hour", 5)  # the mayor's walk starts at 6
    for name in ("pos", "move", "path"):
        monkeypatch.setattr(special, name, getattr(special, name))
    monkeypatch.setattr(special, "dragon", _sure_breath(special.dragon))
    limbo_area = _room(ROOM).in_area
    for area in instance.areas.values():
        monkeypatch.setattr(area, "age", 30 if area is limbo_area else 0)
        monkeypatch.setattr(area, "empty", area is not limbo_area)
    yield


def test_update_handler_survives_200_pulses_in_a_busy_room(
    discord, booted_world, monkeypatch, pinned_tick
):
    room = _room(ROOM)
    world_before = _world()
    objects_before = _objects()
    ran = set()
    chars, _items = _populate(room, ran)
    for name in EFFECTS:
        monkeypatch.setattr(effects, name, _counted(getattr(effects, name), ran))
    monkeypatch.setattr(update, "fight", _AggrCountingFight(ran))
    # init_descriptor puts each new descriptor at the head of the list
    # (stock new_descriptor), so empty it first: this test's descriptors
    # must never reach the real one.
    monkeypatch.setattr(merc, "descriptor_list", [])
    for c in chars:
        if not c.is_npc() and c.desc:
            _playing(c)
    real_characters = instance.characters
    tick_only(monkeypatch, *chars)
    try:
        for _ in range(PULSES):
            comm.game_pulse()

        assert discord.drain() == []
        assert ran == set(special.spec_table) | set(EFFECTS) | {AGGR_ATTACK}
        assert handler_game.time_info.hour == 5 + 8  # eight ticks
        monkeypatch.setattr(instance, "characters", real_characters)
        assert _world_changes(world_before) == []
        assert _object_changes(objects_before) == []
    finally:
        # Put the boot world back, then take out everything this test made
        # (corpses and spilled objects included), before the fixture
        # teardown undoes the patches.
        _restore_world(world_before)
        for cid in [c for c in real_characters if c not in world_before]:
            ch = real_characters.get(cid)
            if ch is not None:
                ch.fighting = None
                ch.extract(True)
        for iid in [i for i in instance.items if i not in objects_before]:
            if iid in instance.items:
                instance.items[iid].extract()
