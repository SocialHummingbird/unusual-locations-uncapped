"""Generate permanent unit-specific upgrade links from the installed roster."""

from pathlib import Path
import re
import sys

from records import read_table
from fourth_records import records
from locations import ABOMINATION, MAD_RESERVE, MAD_MISCAST

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from check import scripts

DEFAULT_DATA = Path.home() / ".local/share/Steam/steamapps/common/Total War WARHAMMER III/data"
UPGRADES = {
    "ulu_derby": ("Da Great Snotling Derby", [("wh_main_effect_character_stat_speed", 20), ("wh_main_effect_character_stat_charge_bonus_add", 25)]),
    "ulu_circuit": ("A Proper Circuit", [("wh_main_effect_character_stat_speed", 40), ("wh_main_effect_character_stat_charge_bonus_add", 50)]),
    "ulu_bones": ("Eight Ribs", [("wh_main_effect_character_stat_armour", 24)]),
    "ulu_anvil": ("The Anvil That Hammers Itself", [
        ("wh_main_effect_character_stat_armour", 10), ("wh_main_effect_character_stat_weapon_strength", 10)]),
    "ulu_lance": ("A Splinter of the Lance", [
        ("wh_main_effect_character_stat_enable_magic_attacks", 1), ("wh_main_effect_character_stat_charge_bonus_add", 20)]),
    "ulu_champion": ("Champion of the Fightin’ Pit", [("wh_dlc08_effect_ability_enable_frenzy", 1)]),
    "ulu_venom": ("Dark Elf Fletchers", [("wh_main_effect_character_stat_enable_poison_attacks", 1)]),
    "ulu_path": ("The Forest Paths", [
        ("wh_main_effect_attribute_enable_stalk", 1), ("wh_main_effect_attribute_enable_vanguard_deployment", 1)]),
    "ulu_eyrie": ("Raised at the Wyvern’s Nest", [
        ("wh_main_effect_character_stat_speed", 20), ("wh_main_effect_character_stat_charge_bonus_add", 25)]),
    "ulu_tusk": ("Nothing Frightens Us Now", [("wh_main_effect_attribute_enable_immune_to_psychology", 1)]),
    "ulu_goblin": ("Da Long Range Waaagh!", [
        ("wh_main_effect_character_stat_range", 5), ("wh_main_effect_character_stat_missile_damage", 10),
        ("wh3_dlc23_effect_character_stat_explosive_damage", 30), ("wh_main_effect_character_stat_ammunition", 10),
        ("wh3_main_effect_force_stat_accuracy", -30)]),
    "ulu_drill": ("Training at Blood Dragon Keep", [
        ("wh_main_effect_force_stat_melee_attack_pct", 10),
        ("wh3_main_effect_force_stat_melee_defence_mult", 10)]),
    "ulu_rifling": ("Dwarfen Engineering", [("wh_main_effect_character_stat_range", 5)]),
}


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
    flyers = {row[4] for row in data["unit_set_to_unit_junctions"] + tables["unit_set_to_unit_junctions"]
              if row[5] == "flying_units" and row[4] and not row[0]}
    # Some ordinary flying units only appear as exclusions from the land set.
    flyers.update(row[4] for row in data["unit_set_to_unit_junctions"]
                  if row[5] == "all_units_excluding_flying" and row[0] and row[4])
    classes = {row[7]: row[5] for row in data["land_units"]}
    artillery = [r for r in data["unit_set_to_unit_junctions"] if r[-1] == "all_land_artillery"]
    assert all(not any(r[:3]) for r in artillery)
    # This private category is separate from aspects, scrap and the Flesh Lab.
    tables["unit_purchasable_effects_categories"].append(("icon_salvage_weapon.png", "ulu_school"))
    for key, (label, effects) in UPGRADES.items():
        tables["effect_bundles"].append((key, label, label, "character", 0, "", True, False, True))
        loc["effect_bundles_localised_title_" + key] = label
        loc["effect_bundles_localised_description_" + key] = label
        tables["unit_purchasable_effects"].append(("wh2_dlc16_throt_flesh_lab_zero_cost_augments",
                                                  key, key, "ulu_school", None))
        for effect, amount in effects:
            tables["effect_bundles_to_effects_junctions"].append((
                key, effect, "character_to_character_own", amount, "start_turn_completed"))
    for unit in data["main_units"] + tables["main_units"]:
        if unit[4] or unit[2] in ("lord", "hero") or not unit[5]:
            continue
        key = unit[14]
        links = tables["unit_purchasable_effect_sets"]
        links.append((key, "ulu_anvil", False))
        links.append((key, "ulu_bones", False))
        if "cavalry" in unit[2] or "chariot" in unit[2] or "chariot" in classes.get(unit[5], ""):
            links.extend([(key, "ulu_derby", False), (key, "ulu_circuit", False)])
        links.append((key, "ulu_drill", False))
        links.append((key, "ulu_tusk", False))
        if unit[2] in ("melee_cavalry", "missile_cavalry", "monstrous_cavalry"):
            links.append((key, "ulu_lance", False))
        if unit[2] == "melee_infantry":
            links.append((key, "ulu_champion", False))
        if unit[2] == "missile_infantry":
            links.extend([(key, "ulu_venom", False), (key, "ulu_path", False)])
        if key in flyers:
            links.append((key, "ulu_eyrie", False))
        if any(r[3] == classes.get(unit[5]) or r[4] == key for r in artillery):
            links.append((key, "ulu_rifling", False))
            links.append((key, "ulu_goblin", False))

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
            ("ulu_thing", "unit_capacity.png", "Unit capacity: %+n for The Thing-Thing"),
            ("ulu_sealed", "vampiric_corruption.png", "Raise Dead is forbidden here")]:
        tables["effects"].append((key, icon, 1 if key == "ulu_gunners" else 0, icon, "campaign", True))
        loc["effects_description_" + key] = title
    tables["effect_bonus_value_unit_record_junctions"].append(("unit_cap", "ulu_thing", ABOMINATION))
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
