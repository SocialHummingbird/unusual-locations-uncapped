"""Build the roster, native recruitment effects and campaign awards."""

from pathlib import Path
import re
import sys

from records import read_table
from fourth_records import records
from locations import LOCKSMITH, MAD_RESERVE, MAD_MISCAST

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from check import scripts

DEFAULT_DATA = Path.home() / ".local/share/Steam/steamapps/common/Total War WARHAMMER III/data"
from training import add_training


def add_recruitment(tables, loc, folder):
    from seventh_records import AUX, records as seventh_records
    pattern = re.compile(r"db/(" + "|".join(AUX) + r"|main_units|land_units|unit_set_to_unit_junctions|"
                         r"unit_abilities|unit_special_abilities|special_ability_to_special_ability_phase_junctions|"
                         r"special_ability_groups|variants|land_units_to_unit_abilites_junctions|special_ability_groups_to_units_junctions|units_to_groupings_military_permissions|faction_set_effect_bundles|plague_effects|unit_variants|factions|cultures_subcultures|faction_set_items|mercenary_pool_to_groups_junctions|mercenary_unit_groups)_tables/data__")
    data = {pattern.fullmatch(p)[1]: read_table(blob, pattern.fullmatch(p)[1])
            for p, blob in scripts(folder / "db.pack", 1, pattern)}
    records(tables, loc, data)
    from sixth_records import defenders
    defenders(tables, loc, data)
    config = seventh_records(tables, loc, data)
    config += "\n" + add_training(tables, loc, data)

    trait = "ulu_mad_cap_taste"
    tables["trait_info"].append((trait,))
    tables["character_traits"].append((trait, 1, False, 1, "personality", 1, None, False))
    tables["character_trait_levels"].append((trait, 1, trait, 1))
    tables["trait_level_effects"].extend([
        (trait, "wh3_main_effect_winds_of_magic_pool_cap", "character_to_force_own_alt_text", MAD_RESERVE),
        (trait, "wh_main_effect_character_stat_miscast", "character_to_character_own", MAD_MISCAST)])
    loc["character_trait_levels_onscreen_name_" + trait] = "A Taste for Mad Caps"
    loc["character_trait_levels_colour_text_" + trait] = "He insists he can stop whenever he likes."
    loc["character_trait_levels_explanation_text_" + trait] = "Recruited in a province where the Mad Cap growers stayed."

    for key, icon, title in [
            ("ulu_gunners", "experience.png", "Recruit rank: %+n for artillery"),
            ("ulu_grafts", "unit_capacity.png", "Healing cap: %+n% for The Locksmith"),
            ("ulu_sealed", "vampiric_corruption.png", "Raise Dead is forbidden here")]:
        tables["effects"].append((key, icon, 1 if key == "ulu_gunners" else 0, icon, "campaign", True))
        loc["effects_description_" + key] = title
    tables["effect_bonus_value_unit_record_junctions"].append(("battle_healing_cap_mod", "ulu_grafts", LOCKSMITH))
    tables["effect_bonus_value_ids_unit_sets"].append(("unit_xp_mod", "ulu_gunners", "all_land_artillery"))
    # The force mercenary cap applies to Regiments of Renown. Raise Dead uses
    # two different pools per race, with some shared units across the four.
    pools = {"wh3_dlc29_vmp_raise_dead_faction", "wh3_dlc29_vmp_raise_dead_province",
             "wh2_dlc11_cst_vampire_pirate_merc_pool", "wh2_dlc11_cst_vampire_pirate_province_pool"}
    groups = {row[1]: row[3] for row in data["mercenary_unit_groups"]}
    dead = {groups[row[0]] for row in data["mercenary_pool_to_groups_junctions"] if row[3] in pools}
    tables["unit_sets"].append(("ulu_raise_dead", False, -1, -1, None))
    for unit in sorted(dead):
        tables["unit_set_to_unit_junctions"].append((False, None, None, None, unit, "ulu_raise_dead"))
    tables["effect_bonus_value_ids_unit_sets"].append(("mercenary_cost_mod", "ulu_sealed", "ulu_raise_dead"))
    positive = {k for r in data["plague_effects"] for k in (r[1], r[3]) if k}
    negative = {k for r in data["plague_effects"] for k in (r[2], r[4]) if k}
    def bundles(keys):
        return {b for b, _, key in data["faction_set_effect_bundles"] if key in keys}
    return data["main_units"], sorted(bundles(negative) - bundles(positive)), config
