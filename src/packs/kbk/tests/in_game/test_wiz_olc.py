"""KBK's commands of olc.c, olc_save.c and sqlite.c (commands/wiz_olc.py)."""

from helpers import _room, run

from rom24 import api, handler_pc, instance


def kstate():
    return api.pack_module("kbk/lib/state.py")


def move(ch, vnum):
    ch.in_room.get(ch)
    _room(vnum).put(ch)


def test_the_editors_say_how_an_area_is_edited_here(players):
    god = players("Olcgod", level=60)
    for command in ("edit room", "aedit", "redit 3001", "medit 3000", "oedit 3000", "asave changed"):
        out = run(god, command)
        assert "src/packs/kbk/areas" in out and "reload kbk/<area>" in out, command
    assert "progs.py" in run(god, "progset obj 3000 wear_prog none")


def test_alist_lists_each_area(players):
    god = players("Olcalist", level=60)
    out = run(god, "alist")
    assert out.startswith("[Num] [Area Name                  ] (lvnum-uvnum) [Filename  ] Sec [Builders  ]\n")
    midgaard = next(area for area in instance.areas.values() if area.name == "Midgaard")
    line = "[%3d] %-29.29s (%-5d-%5d) %-12.12s [9] [None      ]\n" % (midgaard.index, "Midgaard", 3000, 3399, "midgaard.are")
    assert line in out
    assert out.count("\n") == len(instance.areas) + 1


def test_alist_free_lists_the_vnums_no_area_has(players):
    god = players("Olcfree", level=60)
    out = run(god, "alist free")
    assert out.startswith("[lvnum-uvnum] Total\n------------- -----\n")
    top = max(area.max_vnum for area in instance.areas.values())
    last = out.splitlines()[-1]
    assert last == "[%-5d-%5d] %5d" % (top + 1, 99999, (99999 - top + 1) + 1)


def test_resets_lists_the_rooms_resets(players):
    god = players("Olcresets", level=60)
    move(god, 3106)
    out = run(god, "resets")
    lines = out.splitlines()
    assert lines[0] == "Resets: M = mobile, R = room, O = object, P = pet, S = shopkeeper"
    assert lines[1].startswith(" No.  Loads    Description")
    baker = instance.npc_templates[3100]
    room = instance.room_templates[3106]
    assert lines[3] == "[ 1] M[ 3100] %-13.13s in room             R[ 3106]  1- 1 %-15.15s" % (baker.short_descr, room.name)
    item = instance.item_templates[3100]
    assert lines[4] == "[ 2] O[ 3100] %-13.13s in the inventory of S[ 3100]       %-15.15s" % (item.short_descr, baker.short_descr)
    # the 7th: the object on the floor of 3106
    floor = instance.item_templates[3200]
    assert lines[9] == "[ 7] O[ 3200] %-13.13s in room             R[ 3106]       %-15.15s" % (floor.short_descr, room.name)
    assert "Edit it there" in run(god, "resets 1 delete")


def test_resets_of_a_room_with_none(players):
    god = players("Olcnone", level=60)
    olc = api.pack_module("kbk/commands/wiz_olc.py")
    move(god, next(v for v in sorted(instance.room_templates) if v >= 3000 and not olc.room_resets(v)))
    assert run(god, "resets") == "No resets in this room.\n"
    assert run(god, "resets nonsense") == ""  # KBK: a word that is no number does nothing


def test_cabalstat(players):
    god, leader, member = players("Olccgod", level=60), players("Olccleader"), players("Olccmember", level=40)
    kstate().char(leader).cabal = kstate().char(member).cabal = "knight"
    try:
        member.save(force=True)
        leader.save(force=True)
        assert run(god, "cabalstat") == "You must either specify a cabal or be a member of a cabal.\n"
        assert run(god, "cabalstat nosuch") == "No such cabal.\n"
        out = run(god, "cabalstat knight")
        assert out.startswith("Member Name     Last Login\n-----------     ----------\n")
        assert "Olccleader      " in out and "Olccmember      " in out
        assert out.endswith("\nTotal Members Found: 2.\n")
        assert run(leader, "cabalstat") == "You aren't the leader of your cabal.\n"
        kstate().char(leader).induct = 5
        out = run(leader, "cabalstat")
        assert "Olccmember" in out and out.endswith("Total Members Found: 2.\n")
        member.level = 51  # above the leader: not shown to it
        member.save(force=True)
        assert run(leader, "cabalstat").endswith("Total Members Found: 1.\n")
        assert run(players("Olccnone"), "cabalstat") == "You aren't in a cabal.\n"
    finally:
        handler_pc.retire_pfile("Olccleader")
        handler_pc.retire_pfile("Olccmember")


def test_charmed_lists_the_saved_pet(players):
    from helpers import spawn_mob

    god, owner = players("Olcchgod", level=60), players("Olccharm")
    assert run(god, "charmed") == "Syntax: charmed <player name>\n"
    owner.save(force=True)
    pet = None
    try:
        assert run(god, "charmed Olccharm") == "No charmed mobs have been recorded for Olccharm.\n"
        pet = spawn_mob(3062, owner.in_room)
        owner.pet = pet.instance_id
        owner.save(force=True)
        out = run(god, "charmed Olccharm")
        assert out == (
            "Num Vnum     Charmed Name\n--------------------------------------------------\n"
            "1 ) 3062   - %s\n" % pet.short_descr
        )
    finally:
        owner.pet = None
        handler_pc.retire_pfile("Olccharm")
        if pet is not None:
            pet.extract(True)


def test_ltrack_and_pktrack_say_what_is_kept(players):
    god = players("Olctrack", level=60)
    assert "has connected." in run(god, "ltrack someone")
    assert run(god, "pktrack wins someone") == "Pktrack does not work yet: no log of player kills is kept here.\n"
