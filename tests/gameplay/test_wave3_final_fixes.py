"""Wave 3 final fix wave: the small items the whole-branch review queued.

Each test pins one item of
.superpowers/sdd/2026-10-09-parity-wave-3/final-fix-wave.md.
"""
import os

from helpers import make_pc, run
from rom24 import instance, settings


def _gone(*things):
    for thing in things:
        if thing is not None and thing.instance_id in instance.characters:
            thing.extract(True)


# --- apickle (port-only immortal command) -----------------------------------


def test_apickle_does_not_raise_and_writes_nothing(booted_world, discord, monkeypatch, tmp_path):
    """The port-only apickle read settings.PAREA_LIST and merc.area_list,
    which do not exist, so it raised AttributeError after its first line.
    Its job (write the pickled areas and the area and social lists into
    the area folder) has been gone since the areas became JSON:
    save.area_pickler is an empty stub."""
    area_dir = tmp_path / "area"
    area_dir.mkdir()
    monkeypatch.setattr(settings, "LEGACY_AREA_DIR", str(area_dir))
    imm = make_pc(name="Pickler", level=60)
    try:
        out = run(imm, "apickle")
        assert out == "Areas are JSON now; there is nothing to pickle.\n"
        assert os.listdir(area_dir) == []
        assert discord.drain() == []
    finally:
        _gone(imm)
