"""The list of tables that are read from and written to JSON files, each with its row class (``tables``)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from rom24.const import (
    GUILDS,
    Guild,
    Race,
    Row,
    attack_table,
    attack_type,
    con_app,
    con_app_type,
    dex_app,
    dex_app_type,
    group_table,
    group_type,
    guild_table,
    int_app,
    int_app_type,
    liq_table,
    liq_type,
    race_class,
    race_table,
    skill_table,
    skill_type,
    str_app,
    str_app_type,
    weapon_table,
    weapon_type,
    wis_app,
    wis_app_type,
    wiznet_table,
    wiznet_type,
)
from rom24.tables import (
    clan_table,
    clan_type,
    position_table,
    position_type,
    sex_table,
    size_table,
)

if TYPE_CHECKING:
    from collections.abc import Callable


def skill_filter(table: dict[str, skill_type]) -> dict[str, skill_type]:
    """Keep the skills with no spell function. A file holds only these; a spell's function comes from pack code."""
    return {k: v for k, v in table.items() if not v.spell_fun}


class SaveToken:
    """One table in the JSON codec: its file name, the table, its row class, and how to filter it or pick a class
    per row."""

    name: str
    # The JSON table codec: one token holds any of the tables below (a dict
    # by name or by number, or size_table's list), and read_tables and
    # write_tables treat each one alike, through JSON.
    table: Any
    row: type[Row] | None  # None: the values are plain (a name, a list)
    filter: Callable[[dict[str, skill_type]], dict[str, skill_type]] | None
    pick: Callable[[str, dict[str, object]], type[Row]] | None  # the class of one row, when they differ

    def __init__(
        self,
        name: str,
        table: Any,  # noqa: ANN401 the JSON table codec: any of the tables below (a dict by name or by number, or a list)
        row: type[Row] | None,
        filter: Callable[[dict[str, skill_type]], dict[str, skill_type]] | None = None,
        pick: Callable[[str, dict[str, object]], type[Row]] | None = None,
    ) -> None:
        self.name = name
        self.table = table
        self.row = row
        self.filter = filter
        self.pick = pick


tables = [
    SaveToken("clan_table", clan_table, clan_type),
    SaveToken("position_table", position_table, position_type),
    SaveToken("sex_table", sex_table, None),
    SaveToken("size_table", size_table, None),
    SaveToken("race_table", race_table, Race, pick=race_class),
    SaveToken("skill_table", skill_table, skill_type, skill_filter),
    SaveToken("group_table", group_table, group_type),
    SaveToken("guild_table", guild_table, Guild, pick=lambda name, _row: GUILDS.table.get(name, Guild)),
    SaveToken("weapon_table", weapon_table, weapon_type),
    SaveToken("str_app", str_app, str_app_type),
    SaveToken("int_app", int_app, int_app_type),
    SaveToken("wis_app", wis_app, wis_app_type),
    SaveToken("dex_app", dex_app, dex_app_type),
    SaveToken("con_app", con_app, con_app_type),
    SaveToken("attack_table", attack_table, attack_type),
    SaveToken("wiznet_table", wiznet_table, wiznet_type),
    SaveToken("liq_table", liq_table, liq_type),
]
