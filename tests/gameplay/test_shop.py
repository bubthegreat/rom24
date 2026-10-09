"""Tier 2: shopkeeping — list, buy, sell.

Selling was fully broken (a string item_type compared against a shop's numeric
buy_type always scored 0, plus a nonexistent ``item.sell_extract`` attribute,
``item.get()`` called with no arg, and a broken ``obj_to_keeper``). These lock
the buy/sell/list loop in the Midgaard general store (room 3010, the grocer).
"""
import pytest

from helpers import make_pc, spawn_item, run
from rom24 import instance, merc, shop_utils


@pytest.fixture(autouse=True)
def _keeper_wealth(booted_world):
    """The shopkeepers are boot mobs that outlive each test, and buy and
    sell move coins into and out of them. Stock do_sell (act_obj.c
    2887-2892) reads a keeper's wealth, so put every keeper's gold and
    silver back after each test; later tests must not depend on order."""
    saved = [
        (ch, ch.gold, ch.silver)
        for ch in instance.characters.values()
        if ch.is_npc() and instance.npc_templates[ch.vnum].pShop
    ]
    yield
    for ch, gold, silver in saved:
        ch.gold, ch.silver = gold, silver


def test_list_shows_stock(booted_world):
    """'list' shows items the keeper has for sale."""
    pc = make_pc(name="Browser", room_vnum=3010)
    out = run(pc, "list")
    assert "torch" in out.lower(), "list did not show the grocer's stock: %r" % out[:120]


def test_buy_adds_item_deducts_coin(booted_world):
    """'buy' gives the player the item and takes coin."""
    pc = make_pc(name="Purchaser", room_vnum=3010)
    pc.gold = 100
    pc.silver = 100
    wealth0 = pc.gold * 100 + pc.silver
    count0 = len(list(pc.inventory))
    run(pc, "buy torch")
    assert len(list(pc.inventory)) == count0 + 1, "buy did not add the item"
    assert pc.gold * 100 + pc.silver < wealth0, "buy did not deduct any coin"


def test_list_shows_unlimited_quantity_for_shop_inventory_items(booted_world):
    """A shop-inventory item (stock's ITEM_INVENTORY) lists with an
    unlimited '--' quantity. Checking ``item.inventory`` (contained
    sub-items) instead of ``item.flags.shop_inventory`` listed it with a
    plain count instead."""
    pc = make_pc(name="Browser2", room_vnum=3010)
    keeper = shop_utils.find_keeper(pc)
    assert keeper is not None, "no shopkeeper found in the grocer's room"
    torch = spawn_item(3030, keeper)
    torch.flags.shop_inventory = True

    out = run(pc, "list")

    lines = [line for line in out.splitlines() if "torch" in line.lower()]
    assert lines, "list did not show the torch: %r" % out[:200]
    assert "--" in lines[0], "shop-inventory torch was not listed as unlimited: %r" % lines[0]


def test_sell_pays_coin_removes_item(booted_world):
    """'sell' pays the player and takes the item away (the fixed path)."""
    pc = make_pc(name="Vendor", room_vnum=3010)
    pc.gold = 0
    pc.silver = 0
    lantern = spawn_item(3031, pc)        # a hooded brass lantern (worth > 0)
    lid = lantern.instance_id
    out = run(pc, "sell lantern")
    assert "you sell" in out.lower(), "sell did not complete: %r" % out
    assert pc.gold * 100 + pc.silver > 0, "sell paid nothing"
    assert lid not in pc.inventory, "sold lantern still in inventory"
