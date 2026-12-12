"""Wave 3 Task 17: the stock save.c and recycle.c audit.

Stock save_char_obj writes the whole character every time it is called:
fwrite_char, then fwrite_obj for what it carries, then fwrite_pet. Then
load_char_obj (new_char, new_pcdata, a few defaults) and fread_char,
fread_obj and fread_pet read it back, with the fixups at the end of
load_char_obj. The port keeps a JSON pfile (PORT-DESIGN). These tests check
the meaning of a save and a load, not the file format. Each test names the
stock lines it follows.
"""
import json
import os

import pytest

from helpers import _room, make_pc, run, spawn_item
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _creation,
    _create_and_quit,
    _log_back_in,
    _pfile_dir,
    _play,
    _type,
    new_login,
)

from rom24 import (
    comm,
    const,
    game_utils,
    handler_game,
    handler_item,
    handler_pc,
    instance,
    merc,
    nanny,
    object_creator,
    passwords,
    pet_persist,
    world_classes,
)
from rom24.flags import AffectFlag, ExitFlag, FormFlag, ImmFlag, PartFlag, PlrFlag

PC_KEY = "__class__/rom24.handler_pc.Pc"
ITEM_KEY = "__class__/rom24.handler_item.Items"


def _player_path(name):
    return os.path.join(_pfile_dir(name), "player.json")


def _read_pfile(name):
    with open(_player_path(name)) as fp:
        return json.load(fp)[PC_KEY]


def _edit_pfile(name, **fields):
    with open(_player_path(name)) as fp:
        data = json.load(fp)
    data[PC_KEY].update(fields)
    with open(_player_path(name), "w") as fp:
        json.dump(data, fp)


def _item_path(name, item_id):
    return os.path.join(_pfile_dir(name), "inventory", "%d-item.json" % item_id)


def _edit_item_file(name, item_id, **fields):
    with open(_item_path(name, item_id)) as fp:
        data = json.load(fp)
    data[ITEM_KEY].update(fields)
    with open(_item_path(name, item_id), "w") as fp:
        json.dump(data, fp)


def _quit_to_disk(pc):
    """Save the character and take it (and what it carries) out of the
    world, as do_quit does, so its pfile can load again."""
    pc.save()
    pc.extract(True)


def _load(name):
    loaded = handler_pc.Pc.load(name)
    assert loaded is not None
    return loaded


def _reload(pc):
    name = pc.name
    _quit_to_disk(pc)
    return _load(name)


def _gone(ch):
    """Extract a character. A loaded character the nanny never placed
    names its room without standing in it: put it there first."""
    if ch is None or ch.instance_id not in instance.characters:
        return
    room = ch.in_room
    if room is not None and ch.instance_id not in room.people:
        ch._environment = None
        room.put(ch)
    ch.extract(True)


def _aff(sn, **kw):
    fields = dict(
        where=merc.TO_AFFECTS,
        type=sn,
        level=10,
        duration=5,
        location=merc.APPLY_NONE,
        modifier=0,
        bitvector=0,
    )
    fields.update(kw)
    return handler_game.AFFECT_DATA(**fields)


# --- save_char_obj (save.c 106-157) -----------------------------------------


def test_a_second_save_within_five_minutes_is_still_written(booted_world):
    """save.c 106-157: save_char_obj writes the pfile on every call. The port
    skipped any unforced save within SAVE_LIMITER (300 s) of the last one."""
    pc = make_pc(name="Ausavetwice", level=10)
    pc.gold = 1
    pc.save()
    pc.gold = 777
    pc.save()
    assert _read_pfile("Ausavetwice")["gold"] == 777
    _gone(pc)


def test_a_password_change_reaches_the_pfile_at_once(booted_world):
    """act_info.c do_password ends with save_char_obj, which always writes.
    The port's throttle dropped the new password when the last save was
    under 300 s old, so the old password stayed on disk."""
    pc = make_pc(name="Aupassword", level=10)
    pc.pwd = passwords.hash_password("oldpass1")
    pc.save()
    out = run(pc, "password oldpass1 newpass2")
    assert "Ok." in out
    assert passwords.verify("newpass2", pc.pwd)
    assert _read_pfile("Aupassword")["pwd"] == pc.pwd
    with open(os.path.join(_pfile_dir("Aupassword"), "login.json")) as fp:
        assert json.load(fp)["pwd"] == pc.pwd
    _gone(pc)


def test_keys_maps_and_items_too_high_are_not_saved(booted_world):
    """save.c fwrite_obj 420-423 ("Castrate storage characters"): a key, a
    map whose value[0] is 0, and any object other than a container more
    than two levels above the character are not written, nor what they
    hold. A container is kept whatever its level."""
    pc = make_pc(name="Aucastrate", level=10)
    key = spawn_item(3120, pc)
    blank_map = spawn_item(3162, pc)
    blank_map.value[0] = 0
    real_map = spawn_item(3163, pc)
    too_high = spawn_item(3005, pc)  # level 42 scimitar
    just_ok = spawn_item(3005, pc)
    just_ok.level = 12  # ch->level < obj->level - 2 is false at 12
    high_bag = spawn_item(1396, pc)  # level 50 container: kept
    bag = spawn_item(3032, pc)
    key_in_bag = spawn_item(3121, bag)
    sword_in_bag = spawn_item(3022, bag)
    held = spawn_item(3005, pc)  # level 42, worn: the slot is not kept
    pc.slots._equipped["held"] = held.instance_id

    kept = {real_map.instance_id, just_ok.instance_id, high_bag.instance_id, bag.instance_id}
    lost = {key.instance_id, blank_map.instance_id, too_high.instance_id, held.instance_id}
    loaded = _reload(pc)
    try:
        assert set(loaded.inventory) == kept
        assert not lost & set(instance.items)
        assert loaded.slots._equipped["held"] is None
        new_bag = instance.items[bag.instance_id]
        assert new_bag.inventory == [sword_in_bag.instance_id]
        assert key_in_bag.instance_id not in instance.items
    finally:
        _gone(loaded)


def test_what_a_too_high_non_container_holds_is_not_saved(booted_world):
    """save.c fwrite_obj 420-423 returns before 528-529, so what an object
    it does not write holds is not written either: a corpse (not
    ITEM_CONTAINER) too far above the character loses its contents with
    it. A low corpse keeps them."""
    pc = make_pc(name="Aucorpse", level=10)
    template = instance.item_templates[merc.OBJ_VNUM_CORPSE_NPC]
    high = object_creator.create_item(template, 0)
    high.level = 50
    pc.put(high)
    inside_high = spawn_item(3022, high)
    low = object_creator.create_item(template, 0)
    low.level = 5
    pc.put(low)
    inside_low = spawn_item(3022, low)
    assert high.item_type == merc.ITEM_CORPSE_NPC
    loaded = _reload(pc)
    try:
        assert high.instance_id not in instance.items
        assert inside_high.instance_id not in instance.items
        assert not os.path.isfile(_item_path("Aucorpse", inside_high.instance_id))
        assert instance.items[low.instance_id].inventory == [inside_low.instance_id]
        assert loaded.inventory == [low.instance_id]
    finally:
        _gone(loaded)


def test_a_save_leaves_no_file_for_an_object_no_longer_carried(booted_world):
    """save.c 136-155: each save rewrites the one pfile, so an object the
    character no longer carries is not in it. The port left the old item
    files in inventory/ for ever (430 of them in one test pfile)."""
    pc = make_pc(name="Austale", level=10)
    sword = spawn_item(3022, pc)
    pc.save()
    assert os.path.isfile(_item_path("Austale", sword.instance_id))
    pc.get(sword)
    _room(3001).put(sword)
    pc.save()
    assert not os.path.isfile(_item_path("Austale", sword.instance_id))
    # Picked up again, unchanged: it must be written again.
    sword.in_room.get(sword)
    pc.put(sword)
    pc.save()
    assert os.path.isfile(_item_path("Austale", sword.instance_id))
    _gone(pc)


def test_a_stale_item_file_is_never_loaded_and_the_next_save_removes_it(booted_world):
    """save.c fread_char reads only the objects the pfile holds. The port's
    load reads each object by an id player.json lists, so an item file no
    id names (left by a save before 5fdebaa) is clutter only: it never
    loads, and the next save removes it."""
    pc = make_pc(name="Austaleload", level=10)
    sword = spawn_item(3022, pc)
    sword_id = sword.instance_id
    loaded = None
    try:
        pc.save()
        stale_id = sword_id + 987654
        with open(_item_path("Austaleload", sword_id)) as fp:
            data = json.load(fp)
        data[ITEM_KEY]["instance_id"] = stale_id
        with open(_item_path("Austaleload", stale_id), "w") as fp:
            json.dump(data, fp)
        _gone(pc)
        loaded = handler_pc.Pc.load(player_name="Austaleload")
        assert loaded.inventory == [sword_id]
        assert stale_id not in instance.items
        loaded.save()
        assert not os.path.isfile(_item_path("Austaleload", stale_id))
        assert os.path.isfile(_item_path("Austaleload", sword_id))
    finally:
        _gone(loaded)


@pytest.mark.parametrize("first", ["bag", "sword"])
@pytest.mark.parametrize("failing", ["bag", "sword"])
def test_a_save_cut_short_loses_no_object(booted_world, monkeypatch, failing, first):
    """save.c 136-155 writes the whole pfile to TEMP_FILE and renames it, so
    a save cut short leaves the last whole pfile. The port's pfile is many
    files: player.json lists the carried objects, and each object's file
    lists what it holds. It wrote player.json first, so a save cut short
    in the object files could leave a moved object in no list at all. Now
    player.json is written last: a cut leaves the old one, which still
    names the old files. An object the old player.json and a container's
    newer file both list loads once, with the first holder to load it."""
    from rom24 import atomic_file

    pc = make_pc(name="Aucutshort", level=10)
    if first == "bag":  # the carried list is newest first
        sword = spawn_item(3022, pc)
        bag = spawn_item(3032, pc)
    else:
        bag = spawn_item(3032, pc)
        sword = spawn_item(3022, pc)
    pc.save()
    pc.get(sword)
    bag.put(sword)
    target = {"bag": bag, "sword": sword}[failing].instance_id
    real_write = atomic_file.write_text

    def cut_short(path, text):
        if path.endswith("%d-item.json" % target):
            raise OSError("No space left on device")
        real_write(path, text)

    monkeypatch.setattr(atomic_file, "write_text", cut_short)
    with pytest.raises(OSError):
        pc.save()
    monkeypatch.setattr(atomic_file, "write_text", real_write)
    pc.extract(True)
    loaded = _load("Aucutshort")
    try:
        assert sword.instance_id in instance.items
        assert bag.instance_id in instance.items
        new_bag = instance.items[bag.instance_id]
        holders = [h for h in (loaded, new_bag) if sword.instance_id in h.inventory]
        assert len(holders) == 1
        assert instance.items[sword.instance_id]._environment == holders[0].instance_id
    finally:
        _gone(loaded)


# --- fwrite_char (save.c 164-327) -------------------------------------------


def test_negative_coins_are_saved_as_zero(booted_world):
    """save.c 205-212: Gold and Silv are written as 0 unless positive."""
    pc = make_pc(name="Aucoins", level=10)
    pc.gold = -5
    pc.silver = -7
    pc.save()
    data = _read_pfile("Aucoins")
    assert (data["gold"], data["silver"]) == (0, 0)
    _gone(pc)


def test_a_fighting_position_is_saved_as_standing(booted_world):
    """save.c 225-226: Pos is POS_STANDING when the character is fighting,
    whether or not it still has a fighting target."""
    pc = make_pc(name="Aufightpos", level=10)
    pc.position = merc.POS_FIGHTING
    pc.save()
    assert _read_pfile("Aufightpos")["position"] == merc.POS_STANDING
    assert pc.position == merc.POS_FIGHTING  # the live character is untouched
    _gone(pc)


def test_the_version_written_is_always_five(booted_world):
    """save.c 174: `Vers 5`, whatever ch->version was read as."""
    pc = make_pc(name="Auversion", level=10)
    pc.version = 3
    pc.save()
    assert _read_pfile("Auversion")["version"] == 5
    assert pc.version == 3
    _gone(pc)


def test_a_character_in_no_room_is_saved_in_the_temple(booted_world):
    """save.c 197-201: Room is 3001 when ch->in_room is NULL."""
    pc = make_pc(name="Aunoroom", level=10)
    pc.in_room.get(pc)
    pc.save()
    data = _read_pfile("Aunoroom")
    assert data["_room_vnum"] == merc.ROOM_VNUM_TEMPLE
    _gone(pc)


def test_an_affect_of_no_skill_is_not_saved(booted_world):
    """save.c 309-312: an affect whose type is not a skill is skipped."""
    pc = make_pc(name="Aubadaff", level=10)
    pc.affected.insert(0, _aff("no such skill"))
    pc.affected.insert(0, _aff("bless"))
    pc.save()
    types = [a["__class__/rom24.handler_game.AFFECT_DATA"]["type"] for a in _read_pfile("Aubadaff")["affected"]]
    assert types == ["bless"]
    _gone(pc)


# --- fread_char and load_char_obj (save.c 539-693, 727-1126) ----------------


def test_affects_come_back_in_reverse_order(booted_world):
    """save.c 309-323 writes ch->affected head first and fread_char 831-853
    puts each one at the head, so a reload reverses the list."""
    pc = make_pc(name="Auaffrev", level=10)
    pc.affected.insert(0, _aff("armor", modifier=-20, location=merc.APPLY_AC))
    pc.affected.insert(0, _aff("bless", modifier=1, location=merc.APPLY_HITROLL))
    pc.affected.insert(0, _aff("sanctuary"))
    loaded = _reload(pc)
    try:
        assert [a.type for a in loaded.affected] == ["armor", "bless", "sanctuary"]
    finally:
        _gone(loaded)


def test_an_act_of_zero_reads_back_as_nosummon(booted_world):
    """save.c fwrite_char 214-215 writes Act only when it is not 0, so a
    load keeps load_char_obj's PLR_NOSUMMON (556)."""
    pc = make_pc(name="Auactzero", level=10)
    pc.act = PlrFlag(0)
    loaded = _reload(pc)
    try:
        assert loaded.act == PlrFlag.NOSUMMON
    finally:
        _gone(loaded)


def test_delete_confirmation_does_not_survive_a_quit(booted_world):
    """save.c 560: load_char_obj sets confirm_delete FALSE and fwrite_char
    never writes it. The port saved it, so after `delete` and a quit, the
    first `delete` of the next login deleted the character."""
    pc = make_pc(name="Auconfirm", level=10)
    run(pc, "delete")
    assert pc.confirm_delete
    loaded = _reload(pc)
    try:
        assert loaded.confirm_delete is False
    finally:
        _gone(loaded)


def test_unsaved_session_fields_start_fresh(booted_world):
    """recycle.c new_char 313-337 and new_pcdata 400-408: fwrite_char never
    writes ch->prefix, the replay buffer, gen_data, timer, wait or daze, so
    a load has new_char's "" and zeros and an empty buffer."""
    pc = make_pc(name="Aufresh", level=10)
    pc.prefix = "say"
    pc.buffer.add("Somebody tells you 'hi'.\n")
    pc.timer = 9
    pc.wait = 12
    pc.daze = 6
    loaded = _reload(pc)
    try:
        assert loaded.prefix == ""
        assert loaded.buffer.string == ""
        assert loaded.gen_data is None
        assert (loaded.timer, loaded.wait, loaded.daze) == (0, 0, 0)
    finally:
        _gone(loaded)


def test_race_values_are_set_again_at_load(booted_world):
    """save.c 631-653: at load, size, dam_type, form and parts come from the
    race, and imm/res/vuln are the race's bits (fwrite_char never writes
    them). The race's skills are added again with group_add."""
    pc = make_pc(name="Aurace", race="elf", level=10)
    elf = const.race_table["elf"]
    pc.size = 4
    pc.dam_type = 3
    pc.form |= FormFlag.UNDEAD
    pc.parts &= ~PartFlag.HEAD
    pc.imm_flags |= ImmFlag.FIRE
    pc.res_flags |= ImmFlag.COLD
    pc.vuln_flags |= ImmFlag.LIGHT
    pc.learned.pop("sneak", None)
    pc.learned["hide"] = 0
    loaded = _reload(pc)
    try:
        assert loaded.size == const.pc_race_table["elf"].size
        assert loaded.dam_type == 17
        assert loaded.form == elf.form
        assert loaded.parts == elf.parts
        assert loaded.imm_flags == elf.imm
        assert loaded.res_flags == elf.res
        assert loaded.vuln_flags == elf.vuln
        assert loaded.learned.get("sneak") == 1
        assert loaded.learned.get("hide") == 1
    finally:
        _gone(loaded)


def test_only_learned_skills_are_kept(booted_world):
    """save.c 291-298 writes a skill only when learned > 0, and fread_char
    1057-1075 drops a name skill_lookup cannot find."""
    pc = make_pc(name="Aulearned", level=10)
    pc.learned = {"dodge": 0, "parry": 40, "no such skill": 75}
    loaded = _reload(pc)
    try:
        assert loaded.learned == {"parry": 40}
    finally:
        _gone(loaded)


def test_aliases_keep_their_order(booted_world):
    """save.c 281-289 writes the aliases in array order and fread_char
    774-788 reads them back in that order, at most MAX_ALIAS of them."""
    pc = make_pc(name="Aualias", level=10)
    pc.alias = {"zz": "say last", "aa": "say first", "mm": "say middle"}
    loaded = _reload(pc)
    try:
        assert list(loaded.alias.items()) == [
            ("zz", "say last"),
            ("aa", "say first"),
            ("mm", "say middle"),
        ]
    finally:
        _gone(loaded)


def test_too_many_aliases_are_cut_at_max_alias(booted_world):
    """save.c fread_char 776-781: past MAX_ALIAS the line is skipped."""
    pc = make_pc(name="Aualiasmax", level=10)
    pc.save()
    _edit_pfile(
        "Aualiasmax",
        alias=[["a%d" % i, "say %d" % i] for i in range(merc.MAX_ALIAS + 2)],
    )
    pc.extract(True)
    loaded = _load("Aualiasmax")
    try:
        assert list(loaded.alias) == ["a%d" % i for i in range(merc.MAX_ALIAS)]
    finally:
        _gone(loaded)


def test_old_dict_aliases_still_load(booted_world):
    """A pfile written before the alias order was kept holds a dict."""
    pc = make_pc(name="Aualiasold", level=10)
    pc.save()
    _edit_pfile("Aualiasold", alias={"bb": "say b", "aa": "say a"})
    pc.extract(True)
    loaded = _load("Aualiasold")
    try:
        assert loaded.alias == {"bb": "say b", "aa": "say a"}
    finally:
        _gone(loaded)


@pytest.mark.parametrize(
    "saved, loaded_title",
    [
        ("  the Implementor", " the Implementor"),  # fread_string skips blanks
        (" the Knight", " the Knight"),
        ("!Shiny", "!Shiny"),
        ("", " "),  # an empty title reads back as one space
    ],
)
def test_a_title_reads_back_the_stock_way(booted_world, saved, loaded_title):
    """save.c fread_char 1086-1098: fread_string skips leading blanks, then a
    space goes in front unless the title starts with . , ! or ?."""
    pc = make_pc(name="Autitle", level=10)
    pc.save()
    _edit_pfile("Autitle", _title=saved)
    pc.extract(True)
    loaded = _load("Autitle")
    try:
        assert loaded.title == loaded_title
    finally:
        _gone(loaded)


def test_time_offline_restores_hit_mana_and_move(booted_world, monkeypatch):
    """save.c fread_char 916-931: at End, hit, mana and move go up by
    (current_time - LogO) * 25 / 7200 percent of what is missing, at most
    100, unless the character is poisoned or plagued."""
    monkeypatch.setattr(merc, "current_time", 1_000_000)
    pc = make_pc(name="Auregen", level=10)
    pc.max_hit, pc.hit = 100, 10
    pc.max_mana, pc.mana = 200, 0
    pc.max_move, pc.move = 50, 49
    _quit_to_disk(pc)
    assert _read_pfile("Auregen")["logoff"] == 1_000_000
    monkeypatch.setattr(merc, "current_time", 1_000_000 + 2 * 60 * 60)  # 25%
    loaded = _load("Auregen")
    try:
        assert (loaded.hit, loaded.mana, loaded.move) == (10 + 22, 0 + 50, 49 + 0)
    finally:
        _gone(loaded)


def test_nine_hours_offline_restores_everything(booted_world, monkeypatch):
    """save.c fread_char 922: `percent = UMIN(percent, 100)`. Nine hours is
    112 percent, so hit, mana and move are full, not past it."""
    monkeypatch.setattr(merc, "current_time", 1_000_000)
    pc = make_pc(name="Auregenfull", level=10)
    pc.max_hit, pc.hit = 100, 10
    pc.max_mana, pc.mana = 200, 0
    pc.max_move, pc.move = 50, 1
    _quit_to_disk(pc)
    monkeypatch.setattr(merc, "current_time", 1_000_000 + 9 * 60 * 60)
    loaded = _load("Auregenfull")
    try:
        assert (loaded.hit, loaded.mana, loaded.move) == (100, 200, 50)
    finally:
        _gone(loaded)


def test_time_offline_restores_nothing_while_poisoned(booted_world, monkeypatch):
    monkeypatch.setattr(merc, "current_time", 1_000_000)
    pc = make_pc(name="Auregenpois", level=10)
    pc.max_hit, pc.hit = 100, 10
    pc.affected_by |= AffectFlag.POISON
    _quit_to_disk(pc)
    monkeypatch.setattr(merc, "current_time", 1_000_000 + 8 * 60 * 60)
    loaded = _load("Auregenpois")
    try:
        assert loaded.hit == 10
    finally:
        _gone(loaded)


def test_a_pfile_with_no_logoff_restores_nothing(booted_world, monkeypatch):
    """save.c 733: lastlogoff starts at current_time, so no LogO, no gain."""
    monkeypatch.setattr(merc, "current_time", 1_000_000)
    pc = make_pc(name="Auregennone", level=10)
    pc.max_hit, pc.hit = 100, 10
    pc.save()
    with open(_player_path("Auregennone")) as fp:
        data = json.load(fp)
    data[PC_KEY].pop("logoff", None)
    with open(_player_path("Auregennone"), "w") as fp:
        json.dump(data, fp)
    pc.extract(True)
    monkeypatch.setattr(merc, "current_time", 1_000_000 + 8 * 60 * 60)
    loaded = _load("Auregennone")
    try:
        assert loaded.hit == 10
    finally:
        _gone(loaded)


@pytest.mark.parametrize(
    "version, level, trust, gold, want_level, want_trust, want_gold",
    [
        (3, 40, 0, 500, 40, 0, 5),  # < 4: gold / 100
        (2, 39, 36, 500, 58, 51, 5),  # < 3: levels and trust remapped
        (2, 30, 0, 500, 30, 0, 5),  # < 3 but not above 35: unchanged
        (4, 40, 0, 500, 40, 0, 500),
        (5, 40, 0, 500, 40, 0, 500),
    ],
)
def test_old_versions_are_brought_up_to_date(
    booted_world, version, level, trust, gold, want_level, want_trust, want_gold
):
    """save.c load_char_obj 666-691: version < 3 maps old immortal levels
    and trust, version < 4 divides gold by 100."""
    pc = make_pc(name="Auversup", level=10)
    pc.save()
    _edit_pfile("Auversup", version=version, level=level, _trust=trust, gold=gold)
    pc.extract(True)
    loaded = _load("Auversup")
    try:
        assert (loaded.level, loaded._trust, loaded.gold) == (want_level, want_trust, want_gold)
    finally:
        _gone(loaded)


def test_version_one_gets_the_basic_skills(booted_world):
    """save.c load_char_obj 658-664: version < 2 adds rom basics, the class
    base and default groups (the default group costs points) and recall
    at 50."""
    pc = make_pc(name="Auversone", guild="cleric", level=10)
    pc.save()
    _edit_pfile("Auversone", version=1, learned={}, group_known={}, points=0)
    pc.extract(True)
    loaded = _load("Auversone")
    try:
        guild = const.guild_table["cleric"]
        assert loaded.group_known.get("rom basics")
        assert loaded.group_known.get(guild.base_group)
        assert loaded.group_known.get(guild.default_group)
        assert loaded.learned.get("recall") == 50
        assert loaded.points > 0
    finally:
        _gone(loaded)


# --- the room (fread_char 1036-1043, nanny CON_READ_MOTD) --------------------


def test_a_stale_room_id_still_returns_the_player_to_the_saved_room(new_login, discord):
    """save.c fread_char 1036-1043 reads Room as a vnum. Room instance ids
    change at every reboot, so the port, which looked the room up by its
    old id, sent every player to the temple after a reboot."""
    d = new_login
    try:
        _create_and_quit(d, "Auroomkeep")
        _edit_pfile("Auroomkeep", _environment=987654321, _room_vnum=3014)
        d = _log_back_in("Auroomkeep")
        assert d.character.in_room.vnum == 3014
        assert discord.drain() == []
    finally:
        if d.character is not None and d.is_connected(nanny.con_playing):
            d.character.extract(True)
        comm.close_socket(d)


def test_a_room_that_no_longer_exists_means_limbo(new_login, discord):
    """save.c 1039-1040: get_room_index NULL gives ROOM_VNUM_LIMBO."""
    d = new_login
    try:
        _create_and_quit(d, "Auroomgone")
        _edit_pfile("Auroomgone", _environment=987654321, _room_vnum=99999)
        d = _log_back_in("Auroomgone")
        assert d.character.in_room.vnum == merc.ROOM_VNUM_LIMBO
        assert discord.drain() == []
    finally:
        if d.character is not None and d.is_connected(nanny.con_playing):
            d.character.extract(True)
        comm.close_socket(d)


def test_a_master_pfile_saved_in_the_void_logs_in_to_the_room_left(new_login, discord):
    """save.c fwrite_char (197-201) writes was_in_room->vnum while the
    character idles in limbo. A pfile the master branch saved in the void
    holds its own room (limbo: _room_vnum 2) and, inlined, the room it
    left (was_in_room). Pc.load dropped was_in_room and trusted
    _room_vnum, so the player logged in to limbo."""
    d = new_login
    temple = _room(merc.ROOM_VNUM_TEMPLE)
    try:
        _create_and_quit(d, "Auvoidmaster")
        # The master format, by hand: Room.put set _environment and
        # _room_vnum to limbo, and to_json inlined the was_in_room Room.
        _edit_pfile(
            "Auvoidmaster",
            _environment=_room(merc.ROOM_VNUM_LIMBO).instance_id,
            _room_vnum=merc.ROOM_VNUM_LIMBO,
            was_in_room={
                "__class__/rom24.handler_room.Room": {
                    "instance_id": temple.instance_id,
                    "vnum": merc.ROOM_VNUM_TEMPLE,
                    "name": temple.name,
                    "special_inventory": [],
                }
            },
        )
        d = _log_back_in("Auvoidmaster")
        assert d.character.in_room is temple
        assert d.character.was_in_room is None
        assert discord.drain() == []
    finally:
        if d.character is not None and d.is_connected(nanny.con_playing):
            d.character.extract(True)
        comm.close_socket(d)


def test_a_stale_room_id_that_is_now_a_mob_is_not_used(booted_world):
    """A reused id that is not a room is not the saved room."""
    pc = make_pc(name="Auroommob", level=10, room_vnum=3014)
    pc.save()
    mob = object_creator.create_mobile(instance.npc_templates[3000])
    _room(3001).put(mob)
    _edit_pfile("Auroommob", _environment=mob.instance_id)
    pc.extract(True)
    loaded = _load("Auroommob")
    try:
        assert loaded._environment == instance.instances_by_room[3014][0]
    finally:
        _gone(loaded)
        mob.extract(True)


# --- fwrite_obj / fread_obj (save.c 405-532, 1344-1664) ----------------------


def test_an_objects_affects_and_extra_descriptions_come_back_reversed(booted_world):
    """save.c fwrite_obj 505-524 writes obj->affected and obj->extra_descr
    head first; fread_obj 1432-1455 and 1480-1491 put each at the head."""
    pc = make_pc(name="Auobjrev", level=10)
    sword = spawn_item(3022, pc)
    sword.affected = [_aff("bless", location=merc.APPLY_HITROLL, modifier=1),
                      _aff("curse", location=merc.APPLY_SAVES, modifier=1)]
    sword.extra_descr = [
        world_classes.ExtraDescrData(keyword="one", description="first\n"),
        world_classes.ExtraDescrData(keyword="two", description="second\n"),
    ]
    loaded = _reload(pc)
    try:
        new_sword = instance.items[sword.instance_id]
        assert [a.type for a in new_sword.affected] == ["curse", "bless"]
        assert [e.keyword for e in new_sword.extra_descr] == ["two", "one"]
    finally:
        _gone(loaded)


def test_an_objects_own_extra_descriptions_reverse_and_the_index_copies_stay(booted_world):
    """fwrite_obj writes only obj->extra_descr; the index's are read live.
    The port keeps a copy of the index's list as the tail of the object's
    own (Task 13), so a reload reverses only the head before it."""
    pc = make_pc(name="Auobjeds", level=10)
    lamp = spawn_item(3031, pc)  # its index has extra descriptions
    index_keys = [ed.keyword for ed in instance.item_templates[3031].extra_descr]
    assert len(index_keys) > 1
    for keyword in ("own1", "own2"):
        lamp.extra_descr.insert(
            0, world_classes.ExtraDescrData(keyword=keyword, description=keyword + "\n")
        )
    loaded = _reload(pc)
    try:
        keys = [ed.keyword for ed in instance.items[lamp.instance_id].extra_descr]
        assert keys == ["own1", "own2"] + index_keys
    finally:
        _gone(loaded)


def test_an_index_spell_affect_copy_comes_back_once(booted_world, monkeypatch):
    """db.c create_object 1957-1959 copies each index APPLY_SPELL_AFFECT
    affect (type -1); fwrite_obj skips type -1 (save.c 507-508), so the
    reload's create_object makes the one copy again, behind the saved
    affects."""
    template = instance.item_templates[3022]
    spell_aff = _aff(-1, location=merc.APPLY_SPELL_AFFECT, bitvector=0)
    monkeypatch.setattr(template, "affected", [spell_aff])
    pc = make_pc(name="Auspellaff", level=10)
    sword = object_creator.create_item(template, 0)
    pc.put(sword)
    sword.affected.insert(0, _aff("bless", location=merc.APPLY_HITROLL, modifier=1))
    loaded = _reload(pc)
    try:
        new_sword = instance.items[sword.instance_id]
        assert [(a.type, a.location) for a in new_sword.affected] == [
            ("bless", merc.APPLY_HITROLL),
            (-1, merc.APPLY_SPELL_AFFECT),
        ]
    finally:
        _gone(loaded)


def test_a_condition_equal_to_the_index_reads_back_as_create_objects(booted_world):
    """save.c fwrite_obj 449-450 writes Cond only when it differs from the
    index; otherwise fread_obj keeps create_object's value, 0 (db.c
    create_object never sets it)."""
    pc = make_pc(name="Aucond", level=10)
    sword = spawn_item(3022, pc)
    other = spawn_item(3022, pc)
    template = instance.item_templates[3022]
    sword.condition = template.condition
    other.condition = 37
    loaded = _reload(pc)
    try:
        assert instance.items[sword.instance_id].condition == 0
        assert instance.items[other.instance_id].condition == 37
    finally:
        _gone(loaded)


def test_an_objects_owner_is_not_saved(booted_world):
    """fwrite_obj never writes obj->owner; fread_obj's create_object leaves
    it NULL."""
    pc = make_pc(name="Auowner", level=10)
    sword = spawn_item(3022, pc)
    sword.owner = "Somebody"
    loaded = _reload(pc)
    try:
        assert instance.items[sword.instance_id].owner == ""
    finally:
        _gone(loaded)


def test_an_object_whose_vnum_is_gone_is_dropped(booted_world, caplog):
    """save.c fread_obj 1369-1372 and 1495-1500: a bad vnum is bugged and
    the incomplete object is freed, not given to the character."""
    pc = make_pc(name="Aubadvnum", level=10)
    sword = spawn_item(3022, pc)
    bag = spawn_item(3032, pc)
    inner = spawn_item(3022, bag)
    pc.save()
    _edit_item_file("Aubadvnum", sword.instance_id, vnum=99999)
    _edit_item_file("Aubadvnum", inner.instance_id, vnum=99998)
    pc.extract(True)
    loaded = _load("Aubadvnum")
    try:
        assert sword.instance_id not in loaded.inventory
        assert sword.instance_id not in instance.items
        assert bag.instance_id in loaded.inventory
        assert instance.items[bag.instance_id].inventory == []
        assert inner.instance_id not in instance.items
        assert "Fread_obj: bad vnum 99999." in caplog.text
    finally:
        _gone(loaded)


# --- fwrite_pet / fread_pet (save.c 330-400, 1129-1340) ----------------------

PET_SHOP_ROOM = 3031


def _player_with_pet(d, name):
    """Create `name`, buy a kitten in the pet shop, and return the live
    character and its pet."""
    for line in _creation(name):
        _type(d, line)
    assert d.is_connected(nanny.con_playing)
    ch = d.character
    ch.in_room.get(ch)
    _room(PET_SHOP_ROOM).put(ch)
    ch.gold = 50
    _play(d, "buy kitten")
    assert ch.pet is not None
    return ch, instance.characters[ch.pet]


def test_a_restored_pet_is_older_than_its_owner(new_login, discord):
    """save.c load_char_obj -> fread_pet 1150 runs create_mobile, which puts
    the pet at the head of char_list; CON_READ_MOTD then puts the owner in
    front of it. The pet is older than its owner in char_list."""
    d = new_login
    try:
        _player_with_pet(d, "Aupetorder")
        _play(d, "quit")
        d = _log_back_in("Aupetorder")
        ch = d.character
        order = list(instance.characters)
        assert ch.pet is not None
        assert order.index(ch.pet) < order.index(ch.instance_id)
        assert discord.drain() == []
    finally:
        if d.character is not None and d.is_connected(nanny.con_playing):
            d.character.extract(True)
        comm.close_socket(d)


def test_a_pets_affects_come_back_reversed(booted_world):
    """save.c fwrite_pet 387-396 and fread_pet 1209-1231: as for the
    character, the reload reverses the list."""
    pc = make_pc(name="Aupetaff", level=10, room_vnum=PET_SHOP_ROOM)
    pc.gold = 50
    run(pc, "buy kitten")
    pet = instance.characters[pc.pet]
    pet.affected.insert(0, _aff("bless"))
    pet.affected.insert(0, _aff("armor"))
    block = pet_persist.pet_block(pc)
    pet.extract(True)
    pc.pet = None
    pc._pet_save = block
    pet_persist.restore_pet(pc)
    try:
        new_pet = instance.characters[pc.pet]
        saved = [a.type for a in block["affected"]]
        assert saved[:2] == ["armor", "bless"]
        assert [a.type for a in new_pet.affected][: len(saved)] == saved[::-1]
    finally:
        _gone(pc)


def test_saving_a_pet_stands_it_up(booted_world):
    """save.c fwrite_pet 367: `pet->position = POS_FIGHTING ? POS_STANDING :
    pet->position` assigns POS_STANDING to the live pet on every save."""
    pc = make_pc(name="Aupetstand", level=10, room_vnum=PET_SHOP_ROOM)
    pc.gold = 50
    run(pc, "buy kitten")
    pet = instance.characters[pc.pet]
    pet.position = merc.POS_SLEEPING
    pc.save()
    try:
        assert pet.position == merc.POS_STANDING
        assert _read_pfile("Aupetstand")["pet_save"]["position"] == merc.POS_STANDING
    finally:
        _gone(pc)


# --- recycle.c new_char / new_pcdata / get_pc_id ------------------------------


def test_a_new_character_has_stock_defaults(booted_world):
    """recycle.c new_char 313-337: trust 0 (get_trust then gives the level),
    dam_type 0 and POS_STANDING. The port gave trust 1, so a mortal past
    level 1 was trusted at level 1, dam_type 17 and position 0 (POS_DEAD).
    Only a pfile load sets dam_type 17 (save.c 639)."""
    ch = handler_pc.Pc("Aunewchar")
    try:
        assert ch._trust == 0
        ch.level = 20
        assert ch.trust == 20
        assert ch.position == merc.POS_STANDING
        assert ch.dam_type == 0
        assert const.attack_table[ch.dam_type].noun == "hit"
    finally:
        ch.instance_destructor()


def test_a_new_mob_has_new_chars_logon_and_played(booted_world, monkeypatch):
    """recycle.c new_char 321: create_mobile's new_char stamps logon with
    current_time, and played is 0, so `score` in a switched mob counts the
    hours from the mob's creation (wave-4 backlog item 9)."""
    monkeypatch.setattr(merc, "current_time", 5_000_000)
    mob = object_creator.create_mobile(instance.npc_templates[3000])
    imm = make_pc(name="Aumobage", level=60, room_vnum=3001)
    _room(3001).put(mob)
    try:
        assert (mob.logon, mob.played) == (5_000_000, 0)
        mob.name = "zzaumobage"
        assert run(imm, "switch zzaumobage") == "Ok.\n"
        monkeypatch.setattr(merc, "current_time", 5_000_000 + 2 * 72000)
        start = len(imm.captured)
        mob.interpret("score")
        assert "19 years old (40 hours)" in "".join(imm.captured[start:])
        mob.interpret("return")
    finally:
        _gone(mob)
        _gone(imm)


def test_every_load_takes_a_fresh_pc_id(booted_world, monkeypatch):
    """save.c load_char_obj 554: ch->id = get_pc_id() before the pfile is
    read, so a returning character uses up an id too (its saved Id then
    overwrites it)."""
    pc = make_pc(name="Aupcid", level=10)
    pc.id = 12345
    pc.save()
    pc.extract(True)
    monkeypatch.setattr(merc, "current_time", 10)
    monkeypatch.setattr(game_utils, "last_pc_id", 500)
    loaded = _load("Aupcid")
    try:
        assert loaded.id == 12345
        assert game_utils.last_pc_id == 501
    finally:
        _gone(loaded)


def test_numbers_on_affects_and_objects_are_saved_as_numbers(booted_world):
    """An affect's bitvector is a number whose family its `where` names, and
    a portal's or container's flags sit in its value list (save.c writes
    both as %d). They may be set from flag members, but a file holds plain
    numbers, as every older build reads them."""
    paf = handler_game.AFFECT_DATA(bitvector=AffectFlag.BLIND)
    (saved,) = json.loads(json.dumps(instance.to_json(paf))).values()
    assert saved["bitvector"] == 1

    bag = spawn_item(3032, _room(merc.ROOM_VNUM_SCHOOL))
    try:
        bag.value[1] = bag.value[1] | ExitFlag.CLOSED
        (saved,) = json.loads(json.dumps(instance.to_json(bag))).values()
        assert saved["value"][1] == bag.value[1]
        assert all(type(v) in (int, str) for v in saved["value"])
    finally:
        bag.extract()
