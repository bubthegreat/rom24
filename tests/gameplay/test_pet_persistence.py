"""Wave 2 Task 11: pet persistence (stock save.c fwrite_pet / fread_pet).

Stock save_char_obj writes a #PET block after the objects, but only when the
pet stands in the owner's room. fread_pet rebuilds the mob from its vnum (an
unknown vnum gives MOB_VNUM_FIDO), overlays the saved fields, links the saved
affects without re-applying their modifiers, sets master/leader/ch->pet, and
restores hit/mana/move by (now - LogO) * 25 / 7200 percent unless the OWNER is
poisoned or plagued. nanny's CON_READ_MOTD then puts the pet in the owner's
room.

The port keeps the block in player.json under "pet_save". Pc.__init__ holds it
in ch._pet_save, and nanny.con_read_motd rebuilds the pet (pet_persist).
"""
import json
import logging
import os

from helpers import _room, make_pc, run
from rom24 import comm, fight, handler_game, handler_pc, instance, merc, nanny, settings
from rom24.miniboa.telnet import TelnetClient
from rom24.flags import ActFlag, AffectFlag

PET_SHOP_ROOM = 3031
OTHER_ROOM = 3001


class _FakeSock:
    def fileno(self):
        return -1

    def send(self, data):
        return len(data)


def _as_after_reboot(name):
    """Room instance ids do not survive a reboot, so a live login finds a
    stale saved room and nanny places the owner at the temple. Clear the
    saved room to take that same path inside one test session."""
    data = _player_json(name)
    data["__class__/rom24.handler_pc.Pc"]["_environment"] = None
    with open(_player_path(name), "w") as fp:
        json.dump(data, fp)


def _login(name, monkeypatch):
    """Load the pfile and enter the game the way nanny does after the password."""
    _as_after_reboot(name)
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    ch = handler_pc.Pc.load(name)
    ch.send = d.send
    ch.desc = d
    d.character = ch
    nanny.con_read_motd(d)
    return ch


def _player_path(name):
    return os.path.join(
        settings.PLAYER_DIR, name[0].lower(), name.capitalize(), "player.json"
    )


def _player_json(name):
    with open(_player_path(name)) as fp:
        return json.load(fp)


def _buy_pet(name, pet="kitten Fluffy"):
    pc = make_pc(name=name, room_vnum=PET_SHOP_ROOM, level=5)
    pc.gold = 10
    pc.silver = 0
    run(pc, "buy %s" % pet)
    assert pc.pet is not None, "the pet purchase failed"
    return pc, instance.characters[pc.pet]


def _gone(ch):
    if ch.instance_id in instance.characters:
        # A pfile load finds its saved room by vnum (save.c fread_char
        # "Room"), but only the MOTD stands the character in it.
        room = ch.in_room
        if room is not None and ch.instance_id not in room.people:
            ch._environment = None
            room.put(ch)
        ch.extract(True)


def test_pet_survives_quit_and_login(booted_world, discord, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc, pet = _buy_pet("Petkeeper")
    old_pet_id = pet.instance_id

    run(pc, "quit")
    loaded = _login("Petkeeper", monkeypatch)
    try:
        assert discord.drain() == []
        assert loaded.pet is not None, "the pet was not restored at login"
        assert loaded.pet != old_pet_id, "ch.pet kept the stale saved id"
        new_pet = instance.characters[loaded.pet]
        assert new_pet.in_room is loaded.in_room, "the pet is not in the owner's room"
        assert new_pet.instance_id in loaded.in_room.people
        assert "fluffy" in new_pet.name.lower(), "the custom name was lost"
        assert "I belong to Petkeeper" in new_pet.description, "the neck tag was lost"
        assert new_pet.affected_by & AffectFlag.CHARM, "AFF_CHARM was lost"
        assert new_pet.act & ActFlag.PET, "ACT_PET was lost"
        assert new_pet.master == loaded.instance_id
        assert new_pet.leader == loaded.instance_id
        assert new_pet.position == merc.POS_STANDING
    finally:
        _gone(loaded)


def test_pet_in_another_room_is_not_saved(booted_world, discord, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc, pet = _buy_pet("Petstray")
    pet.in_room.get(pet)
    _room(OTHER_ROOM).put(pet)

    run(pc, "quit")
    assert _player_json("Petstray")["__class__/rom24.handler_pc.Pc"].get("pet_save") is None
    loaded = _login("Petstray", monkeypatch)
    try:
        assert discord.drain() == []
        assert loaded.pet is None, "a pet in another room at save time must be lost"
    finally:
        _gone(loaded)


def test_dead_owner_saves_no_pet(booted_world, discord, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc, pet = _buy_pet("Petmourner")
    pet_id = pet.instance_id

    fight.raw_kill(pc)  # extract(False) runs nuke_pets first
    assert pet_id not in instance.characters
    pc.save(force=True)
    _gone(pc)

    loaded = _login("Petmourner", monkeypatch)
    try:
        assert discord.drain() == []
        assert loaded.pet is None, "the pet came back after the owner died"
    finally:
        _gone(loaded)


def _save_pet_at_quarter_regen(name, monkeypatch, owner_poisoned):
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(merc, "current_time", 1_000_000)
    pc, pet = _buy_pet(name)
    pet.max_hit, pet.hit = 100, 20
    pet.max_mana, pet.mana = 100, 20
    pet.max_move, pet.move = 100, 20
    if owner_poisoned:
        pc.affected_by |= AffectFlag.POISON
    run(pc, "quit")
    # Two hours later: percent = 7200 * 25 / 7200 = 25.
    monkeypatch.setattr(merc, "current_time", 1_000_000 + 2 * 60 * 60)
    return _login(name, monkeypatch)


def test_pet_regens_a_quarter_after_two_hours(booted_world, discord, monkeypatch):
    loaded = _save_pet_at_quarter_regen("Petrester", monkeypatch, owner_poisoned=False)
    try:
        assert discord.drain() == []
        pet = instance.characters[loaded.pet]
        # 20 + (100 - 20) * 25 / 100 = 40
        assert (pet.hit, pet.mana, pet.move) == (40, 40, 40)
        assert (pet.max_hit, pet.max_mana, pet.max_move) == (100, 100, 100)
    finally:
        _gone(loaded)


def test_poisoned_owner_blocks_pet_regen(booted_world, discord, monkeypatch):
    loaded = _save_pet_at_quarter_regen("Petsickly", monkeypatch, owner_poisoned=True)
    try:
        assert discord.drain() == []
        pet = instance.characters[loaded.pet]
        assert (pet.hit, pet.mana, pet.move) == (20, 20, 20)
    finally:
        _gone(loaded)


def test_unknown_vnum_loads_a_fido_and_logs_a_bug(booted_world, discord, monkeypatch, caplog):
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc, pet = _buy_pet("Petorphan")
    run(pc, "quit")

    data = _player_json("Petorphan")
    data["__class__/rom24.handler_pc.Pc"]["pet_save"]["vnum"] = 99_999_999
    with open(_player_path("Petorphan"), "w") as fp:
        json.dump(data, fp)

    with caplog.at_level(logging.ERROR, logger="rom24.pet_persist"):
        loaded = _login("Petorphan", monkeypatch)
    try:
        assert discord.drain() == []
        assert "Fread_pet: bad vnum 99999999" in caplog.text
        new_pet = instance.characters[loaded.pet]
        assert new_pet.vnum == merc.MOB_VNUM_FIDO
        assert "fluffy" in new_pet.name.lower(), "the saved name overlays the fido"
        assert new_pet.in_room is loaded.in_room
    finally:
        _gone(loaded)


def test_quit_fades_the_pet_but_keeps_the_saved_block(booted_world, discord, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc, pet = _buy_pet("Petfader")
    pet_id = pet.instance_id
    pet_vnum = pet.vnum

    run(pc, "quit")

    assert pet_id not in instance.characters, "quit left the pet in the world"
    block = _player_json("Petfader")["__class__/rom24.handler_pc.Pc"]["pet_save"]
    assert block["vnum"] == pet_vnum
    assert "fluffy" in block["name"].lower()
    assert discord.drain() == []


def test_saved_affects_load_without_reapplying_modifiers(booted_world, discord, monkeypatch):
    """fread_pet links each affect directly; the saved AMod already holds it."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc, pet = _buy_pet("Petbuffer")
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = "giant strength"
    af.level = 10
    af.duration = 5
    af.location = merc.APPLY_STR
    af.modifier = 2
    af.bitvector = 0
    pet.affect_add(af)
    strength_mod = pet.mod_stat[merc.STAT_STR]
    unknown = handler_game.AFFECT_DATA()
    unknown.type = "no such skill"
    pet.affected.append(unknown)  # fwrite_pet skips an unknown skill

    run(pc, "quit")
    loaded = _login("Petbuffer", monkeypatch)
    try:
        assert discord.drain() == []
        new_pet = instance.characters[loaded.pet]
        assert new_pet.is_affected("giant strength")
        assert not new_pet.is_affected("no such skill")
        assert new_pet.mod_stat[merc.STAT_STR] == strength_mod, "the modifier was applied twice"
    finally:
        _gone(loaded)


def test_save_before_the_motd_keeps_the_pending_pet(booted_world, discord, monkeypatch):
    """An autosave between the pfile load and the MOTD must not drop the pet.

    Stock builds the pet inside load_char_obj, so a save in that window still
    writes it. The port rebuilds it at the MOTD, so the pending block is
    written back as it was.
    """
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc, pet = _buy_pet("Petwaiter")
    run(pc, "quit")

    _as_after_reboot("Petwaiter")
    waiting = handler_pc.Pc.load("Petwaiter")
    assert waiting.pet is None
    waiting.save(force=True)
    _gone(waiting)

    loaded = _login("Petwaiter", monkeypatch)
    try:
        assert discord.drain() == []
        assert loaded.pet is not None, "a save before the MOTD dropped the pet"
        assert "fluffy" in instance.characters[loaded.pet].name.lower()
    finally:
        _gone(loaded)
