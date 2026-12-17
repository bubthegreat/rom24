"""KBK magic.c spells, second half, the last part (spells/spells_magicB_e.py)."""

import pytest
from helpers import _room, pin_range, spawn_item, spawn_mob

from rom24 import api, const, fight, handler_magic, instance, merc
from rom24.flags import ActFlag, AffectFlag, ExtraFlag

CITYGUARD = 3060
SWORD = 3022


def cast_on(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


def cast_named(name, ch, target_name, target=None, kind=merc.TARGET_NONE):
    handler_magic.target_name = target_name
    cast_on(name, ch, target, kind=kind)


@pytest.fixture
def saves(monkeypatch):
    """saves(answer): every saving throw answers so."""

    def pin(answer):
        monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: answer)

    pin(False)
    return pin


@pytest.fixture
def mobs():
    made = []

    def make(vnum, room, level=None, hit=30000):
        mob = spawn_mob(vnum, room, level=level)
        mob.hit = mob.max_hit = hit
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def move(ch, room):
    ch.in_room.get(ch)
    room.put(ch)


def kbk(paf):
    return paf.packs["kbk"]


def wild_room():
    for vnum, template in instance.room_templates.items():
        if template.sector_type not in (merc.SECT_CITY, merc.SECT_INSIDE) and instance.instances_by_room.get(vnum):
            return _room(vnum)
    raise AssertionError("no wild room")


# --- damage ---------------------------------------------------------------------------


@pytest.mark.parametrize("name", ["mental knife", "light of heaven"])
def test_mental_knife_and_light_of_heaven(players, said, mobs, saves, monkeypatch, name):
    ch = players("Mbknife", guild="channeler")
    guard = mobs(CITYGUARD, ch.in_room)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on(name, ch, guard)
    assert guard.hit < 30000 and name in said(ch)
    fight.stop_fighting(ch, True)


def test_crushing_hand_stuns_on_a_low_roll(players, said, mobs, saves, monkeypatch):
    ch = players("Mbcrush", guild="channeler")
    guard = mobs(CITYGUARD, ch.in_room)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("crushing hand", ch, guard)
    out = said(ch)
    assert "You create a huge spectral hand to brutally pummel" in out
    assert "appears to be stunned by the blow." in out and guard.wait == 2 * merc.PULSE_VIOLENCE
    assert guard.hit < 30000
    fight.stop_fighting(ch, True)


def test_nova_sears_the_room_but_the_caster(players, said, mobs, saves, monkeypatch):
    ch = players("Mbnova", guild="channeler")
    guard = mobs(CITYGUARD, ch.in_room)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("nova", ch, None, kind=merc.TARGET_NONE)
    out = said(ch)
    assert "You utter the words 'iaza'." in out and "is seared by the blistering heat of your spell." in out
    assert guard.hit < 30000 and ch.wait == 2 * merc.PULSE_VIOLENCE
    fight.stop_fighting(ch, True)


def test_incinerate_burns_and_ashes(players, said, mobs, saves, monkeypatch):
    ch = players("Mbburn", guild="channeler")
    guard = mobs(CITYGUARD, ch.in_room)
    pin_range(monkeypatch, lambda low, high: low)
    saves(True)
    cast_on("incinerate", ch, guard)
    assert guard.hit < 30000 and not guard.is_affected("incinerate") and ch.mana == 950
    assert "Chanting incantations, you step up to" in said(ch)
    fight.stop_fighting(ch, True)
    fight.stop_fighting(guard, True)
    saves(False)
    victim = mobs(CITYGUARD, ch.in_room)
    victim.level, ch.packs["kbk"].newbie, exp = 50, False, ch.exp
    cast_on("incinerate", ch, victim)
    assert "collapses into a pile of ash!" in said(ch) and ch.exp == exp  # KBK magic.c 10436 raw_kill: no reward
    assert victim.instance_id not in instance.characters


def test_hand_of_vengeance_strikes_only_criminals(players, said, mobs, saves, monkeypatch):
    ch = players("Mbvenge", guild="paladin")
    guard = mobs(CITYGUARD, ch.in_room)
    guard.act &= ~ActFlag.GAIN
    cast_on("hand of vengeance", ch, guard)
    assert "The Immortal of Enforcer frowns upon the abuse of this power." in said(ch) and guard.hit == 30000
    guard.act |= ActFlag.GAIN  # KBK's PLR_CRIMINAL is this bit of a mob's act
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("hand of vengeance", ch, guard)
    assert "A huge clenched fist appears above" in said(ch) and guard.hit < 30000
    assert guard.wait == 24
    fight.stop_fighting(ch, True)


# --- affects --------------------------------------------------------------------------


def test_garble(players, said, mobs, saves):
    ch = players("Mbgarble", guild="channeler")
    cast_on("garble", ch, ch)
    assert "Garble whose speech?" in said(ch)
    guard = mobs(CITYGUARD, ch.in_room)
    cast_on("garble", ch, guard)
    assert "You have garbled" in said(ch)
    paf = guard.affected[-1]
    assert (paf.duration, kbk(paf).aftype, kbk(paf).affect_list_msg) == (10, 2, "garbles speech and prevents casting")
    cast_on("garble", ch, guard)
    assert "speech is already garbled." in said(ch)


def test_deafen(players, said, mobs, saves, monkeypatch):
    ch = players("Mbdeafen", guild="channeler")
    cast_on("deafen", ch, ch)
    assert "Deafen who?" in said(ch)
    guard = mobs(CITYGUARD, ch.in_room)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("deafen", ch, guard)
    assert "You have deafened" in said(ch) and guard.is_affected("deafen")
    assert guard.affected[-1].duration == 3
    saves(True)
    other = mobs(CITYGUARD, ch.in_room)
    cast_on("deafen", ch, other)
    assert "You failed to deafen" in said(ch) and not other.is_affected("deafen")


def test_confuse_turns_the_victim_on_the_room(players, said, mobs, saves):
    ch = players("Mbconfuse", guild="channeler")
    guard = mobs(CITYGUARD, ch.in_room)
    cast_on("confuse", ch, guard)
    assert "is very confused." in said(ch) and guard.is_affected("confuse")
    assert guard.fighting is not None
    cast_on("confuse", ch, guard)
    assert "is already thoroughly confused." in said(ch)
    fight.stop_fighting(guard, True)


def test_wraithform_and_a_lich_flies(players, said):
    ch = players("Mbwraith", guild="necromancer")
    cast_on("wraithform", ch, ch)
    assert {kbk(paf).affect_list_msg for paf in ch.affected} == {
        "reduces damage taken by 35%",
        "grants immunity to most bashing attempts",
    }
    assert "You become briefly insubstantial" in said(ch) and not ch.is_affected(AffectFlag.FLYING)
    cast_on("wraithform", ch, ch)
    assert "You are already partially in the Prime Negative Plane." in said(ch)
    lich = players("Mblich", guild="necromancer")
    lich.race = const.race_table["lich"]
    cast_on("wraithform", lich, lich)
    assert len(lich.affected) == 3 and lich.is_affected(AffectFlag.FLYING)


def test_unholy_affinity(players, said):
    ch = players("Mbaffinity", guild="anti-paladin")
    cast_on("unholy affinity", ch, ch)
    paf = ch.affected[-1]
    assert (paf.duration, kbk(paf).owner_name, kbk(paf).affect_list_msg) == (
        6,
        "Mbaffinity",
        "grants immunity to most disarm attempts",
    )
    assert "You feel a strange affinity for your unholy weapon" in said(ch)
    cast_on("unholy affinity", ch, ch)
    assert "You are already in tune with your unholy weapon." in said(ch)


def test_ward_of_diminution_and_its_timer(players, said):
    ch = players("Mbward", guild="channeler")
    cast_on("ward of diminution", ch, ch)
    assert "A shield of pure mana forms around you." in said(ch)
    assert sorted((paf.type, paf.duration) for paf in ch.affected) == [("ward of diminution", 6), ("ward timer", 24)]
    assert kbk(next(paf for paf in ch.affected if paf.type == "ward timer")).name == "ward of diminution"
    cast_on("ward of diminution", ch, ch)
    assert "You are already shielded by a ward of diminution." in said(ch)
    ch.affect_strip("ward of diminution")
    cast_on("ward of diminution", ch, ch)
    assert "You cannot yet gather the energies" in said(ch)


def test_exude_health(players, said, monkeypatch):
    ch = players("Mbexude", guild="healer", level=51)  # KBK gives it at 51
    ch.learned["exude health"] = 100
    vnum = next(
        vnum
        for vnum, item in instance.item_templates.items()
        if 0 < item.packs["kbk"].limit <= 12
        and item.extra_flags & ExtraFlag.MAGIC
        and not item.extra_flags & (ExtraFlag.GLOW | ExtraFlag.INVIS)
        and item.material != "energy"
    )
    item = spawn_item(vnum, ch)
    item.level = 10
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("exude health", ch, item, kind=merc.TARGET_ITEM)
    limit = instance.item_templates[vnum].packs["kbk"].limit
    paf = ch.affected[-1]
    f32 = api.pack_module("kbk/lib/fight.py").f32
    want = int(f32(f32(50 + (12 - limit) * 10) * 1.05))
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_HIT, want, 41)
    assert "vanishes in an eruption of mana" in said(ch) and item.instance_id not in instance.items
    item = spawn_item(vnum, ch)
    cast_on("exude health", ch, item, kind=merc.TARGET_ITEM)
    assert "You can't exude another item yet." in said(ch)
    ch.affect_strip("exude health")
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("exude health", ch, item, kind=merc.TARGET_ITEM)
    assert "explodes into fragments" in said(ch)


# --- objects and the world ------------------------------------------------------------


def test_unholy_bless_one_weapon_each(players, said):
    ch = players("Mbbless", guild="anti-paladin")
    sword = spawn_item(SWORD, ch)
    cast_named("unholy bless", ch, sword.name.split()[0])
    assert "feels strangely alive in your hands" in said(ch)
    assert [(paf.location, paf.modifier) for paf in sword.affected] == [
        (merc.APPLY_MANA, 50),
        (merc.APPLY_HIT, 50),
        (merc.APPLY_DAMROLL, 1),
        (merc.APPLY_HITROLL, 1),
    ]
    assert all(kbk(paf).owner_name == "Mbbless" for paf in sword.affected) and sword.enchanted
    assert kbk(ch.affected[-1]).aftype == 5  # AFT_INVIS
    second = spawn_item(SWORD, ch)
    cast_named("unholy bless", ch, second.name.split()[0])
    assert "You already have an unholy weapon somewhere in Thera." in said(ch)
    sword.extract()
    cast_named("unholy bless", ch, "nothing")
    assert "You are not carrying that." in said(ch)


def test_chaos_blade(players, said):
    ch = players("Mbchaos", guild="anti-paladin")
    cast_on("chaos blade", ch, None, kind=merc.TARGET_NONE)
    blade = next(instance.items[number] for number in ch.inventory if instance.items[number].vnum == 9903)
    assert blade.timer == 58 and ch.mana == 970 and "You create a blade of chaos!" in said(ch)
    cast_on("chaos blade", ch, None, kind=merc.TARGET_NONE)
    assert "You still have the blade!" in said(ch)


def test_eyes_of_intrigue_looks_from_afar(players, said, mobs, saves, monkeypatch):
    ch = players("Mbeyes", guild="thief")
    far = mobs(CITYGUARD, _room(3001))
    far.name = "mbfarguard"
    here = ch.in_room
    pin_range(monkeypatch, lambda low, high: low)
    cast_named("eyes of intrigue", ch, "mbfarguard")
    assert far.in_room.name in said(ch) and ch.in_room is here
    paf = next(paf for paf in ch.affected if paf.type == "eyes of intrigue")
    assert (paf.duration, kbk(paf).aftype) == (5, 5) and ch.wait == 4 * merc.PULSE_VIOLENCE
    cast_named("eyes of intrigue", ch, "mbfarguard")
    assert "You cannot call upon your spy network again so soon." in said(ch)


def test_scrying_needs_the_orb(players, said, saves):
    ch = players("Mbscry", guild="channeler")
    far = players("Mbscried", room_vnum=3001)
    cast_named("scrying", ch, "Mbscried")
    assert "You must be with the Seneschal and the Orb of Magic" in said(ch)
    move(ch, _room(5805))
    cast_named("scrying", ch, "Mbscried")
    assert far.in_room.name in said(ch) and ch.in_room.vnum == 5805
    assert "You feel somebody is watching you." in said(far)


def test_beast_call(players, said, mobs, saves, monkeypatch):
    ch = players("Mbbeast", guild="ranger")
    guard = mobs(CITYGUARD, ch.in_room)
    if ch.in_room.sector_type in (merc.SECT_CITY, merc.SECT_INSIDE):
        cast_on("beast call", ch, guard)
        assert "You must be in a wilderness area to call beasts." in said(ch)
    room = wild_room()
    move(ch, room)
    guard.in_room.get(guard)
    room.put(guard)
    cast_on("beast call", ch, guard)
    assert "You call out to nature and" in said(ch)
    beast = next(mob for mob in instance.characters.values() if mob.is_npc() and mob.master == ch.instance_id)
    assert beast.vnum == 2950 and beast.level == ch.level and beast.is_affected(AffectFlag.CHARM)
    assert [paf.duration for paf in ch.affected if paf.type == "beast call"] == [12]
    cast_on("beast call", ch, guard)
    assert "You can't call for more than one beast at a time." in said(ch)
    for one in (beast, guard):
        fight.stop_fighting(one, True)
    beast.extract(True)
