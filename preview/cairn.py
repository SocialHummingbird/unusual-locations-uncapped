"""Ordinary Slayers. Keep the settlement owner’s source separate from the minor cult."""

SLAYERS = "wh_main_dwf_inf_slayers"
# WH3 already grants Dwarfs permission. These are the other playable military
# groups, including factions with their own roster within a subculture.
GROUPS = (
    "wh2_dlc09_tomb_kings", "wh2_dlc09_tomb_kings_arkhan", "wh2_dlc11_group_vampire_coast",
    "wh2_dlc11_group_vampire_coast_sartosa", "wh2_dlc16_group_drycha", "wh2_main_def", "wh2_main_hef",
    "wh2_main_hef_imrik", "wh2_main_lzd", "wh3_cp1_group_cth_bhashiva", "wh3_dlc25_group_elspeth",
    "wh3_dlc29_nag_group_undead_legions", "wh3_main_cth", "wh3_main_def_morathi", "wh3_main_ksl",
    "wh3_main_ogr", "wh_dlc05_group_wood_elves", "wh_main_group_bretonnia", "wh_main_group_empire",
    "wh_main_group_empire_golden_order", "wh_main_group_empire_reikland", "wh_main_group_teb",
    "wh_main_group_vampire_counts",
)


def add_cairn(t, loc):
    level = "ulu_cairn_muster"
    slot = "ulu_cairn_volunteers"
    t["slot_sets"].append((slot, None, "MINOR_CULT_CANNOT_REMOVE", None))
    t["slot_set_items"].append((63772222, "wh3_main_minor_cults", "foreign", slot, None))
    base = next(r for r in t["building_levels"] if r[0] == "ulu_cairn_1")
    t["building_levels"].append((level, base[1], 1, 1, 0, *base[5:]))
    t["building_units_allowed"].append((level, SLAYERS, 0, 63772222, 0, None, False))
    t["units_to_groupings_military_permissions"].extend((SLAYERS, group) for group in GROUPS)
    t["unit_sets"].append((level, False, -1, -1, None))
    t["unit_set_to_unit_junctions"].append((False, None, None, None, SLAYERS, level))
    t["effects"].append((level, "experience.png", 0, "experience.png", "campaign", True))
    t["effect_bonus_value_ids_unit_sets"].append(("unit_xp_mod", level, level))
    loc["effects_description_" + level] = "Recruit rank: %+n for Slayers"
    loc["ulu_cairn_volunteers"] = "The Slayer’s Cairn"
