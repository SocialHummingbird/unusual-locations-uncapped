"""Apply port wealth to the host's one primary building while the ship is present."""

import re

from check import scripts
from locations import WRECK_INCOME
from records import read_table


def primary_levels(folder):
    pattern = re.compile(r"db/(building_chain_set_items|building_levels)_tables/data__")
    records = {pattern.fullmatch(path)[1]: read_table(blob, pattern.fullmatch(path)[1])
               for path, blob in scripts(folder / "db.pack", 1, pattern)}
    chains = {chain for chain, remove, group, _ in records["building_chain_set_items"]
              if not remove and "_primary_core_" in group and "horde" not in group}
    return sorted({key for key, chain, *_ in records["building_levels"]
                   if chain in chains and chain != "wh2_dlc12_dummy_nuclear_ruins"})


def port_income(tables, loc, folder):
    # Flat GDP on a foreign building only contributes to the region's bonus
    # value. WH3 calculates taxable port wealth on a normal building instance.
    marker = "ulu_wreck_ashore"
    tables["building_effect_context_expressions"].append((
        'Region.IsEffectBundleActive("ulu_wreck_harbour") == true', marker, True, False))
    loc["building_effect_context_expressions_display_text_" + marker] = "When the Wretched Wreck is present"
    for level in primary_levels(folder):
        tables["building_effects_junction"].append((
            level, "wh_main_effect_economy_gdp_trade_sea", "building_to_building_own",
            WRECK_INCOME, WRECK_INCOME, 0, marker))
