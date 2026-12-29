"""Regression checks for the local training sites and the Keepers of the Pyre."""

from collections import Counter
from math import isclose
import re

from keepers import KEEPERS, SILVER, PYRE, HALO, FLAMES
from records import read_table
from sixth_records import ABILITIES as UNIT_ABILITIES, PHASES
from training import LESSONS, TEACHERS, ORDERS, FILTERS, ARMY_STATS, ABILITIES, classes


OLD = {"ulu_" + k for k in ("rifling", "drill", "eyrie", "tusk", "goblin", "lance", "champion",
                            "venom", "path", "anvil", "derby", "circuit", "bones")}
RETIRED = {"unit_purchasable_effect_sets", "unit_purchasable_effects", "unit_purchasable_effects_categories"}
ORDER_TEXT = {"ulu_order_" + phase for phase in (*ORDERS, "pit", "workshop", "guild")}


def check_training(tables, texts, mod, units, vanilla):
    assert not RETIRED.intersection(tables)
    assert all(x not in mod for x in (b"ulu_school", b"purchase_unit", b"unit_purchasable",
                                      b"get_purchased_effect", b"apply_purchasable"))
    for name in ("effect_bundles", "effect_bundles_to_effects_junctions"):
        assert OLD.isdisjoint(r[0] for r in tables[name])
    effects = {r[0] for r in read_table(vanilla["effects"], "effects") + tables["effects"]}
    scopes = {r[0] for r in read_table(vanilla["campaign_effect_scopes"], "campaign_effect_scopes")}
    assert "region_to_province_own_unseen" in scopes and b'"region_to_province_own_unseen"' in mod
    assert len(ORDERS) == len(LESSONS) == len(TEACHERS) == len(OLD) == 13
    assert {key for key in texts if key.startswith("ulu_order_")} == ORDER_TEXT
    assert all(texts[key] and "%%" not in texts[key] for key in ORDER_TEXT)
    assert texts["ulu_order_bones"] == "Armour: +24"
    assert texts["ulu_order_pit"].count("%d") == 1
    assert texts["ulu_training_title"] == "Local training"
    assert b"ui/common ui/tooltip_centred_title_and_text" in mod
    assert b"card:SetTooltipText" not in mod
    assert {r[0] for r in tables["effect_bundles"] if r[0].startswith("ulu_training_")} == {
        "ulu_training_" + k for k in ORDERS}
    for k, bonuses in ORDERS.items():
        entry = k + "={" + ",".join(f'{{"{s}",{n}}}' for s, n in bonuses) + "}"
        assert entry.encode() in mod and all(s in effects and n > 0 for s, n in bonuses), k
    assert ORDERS["bones"] == (("wh3_dlc24_unit_stat_bonus_armour", 24),)
    assert ORDERS["derby"] == ORDERS["racing"] == (("ulu_local_racing_charge", 25),)
    assert ORDERS["circuit"] == (("ulu_local_racing_charge", 50),)
    assert ORDERS["anvil"] == ORDERS["smiths"]
    assert {trait for _, _, lord, hero in TEACHERS for trait in (lord, hero) if trait} == LESSONS.keys()
    assert {phase for _, phase, lord, _ in TEACHERS if lord == "dwarfen_tuition"} == {"workshop", "guild"}
    for name, lesson in LESSONS.items():
        key = "ulu_" + name
        assert key.encode() in mod and texts["character_trait_levels_onscreen_name_" + key] == lesson.title
        assert (key, 1, key, 1) in tables["character_trait_levels"]
        assert {r[1:] for r in tables["trait_level_effects"] if r[0] == key} == set(lesson.effects)
        for stat, scope, amount in lesson.effects:
            assert stat in effects and scope in scopes and amount > 0, (key, stat)
    data = {name: read_table(vanilla[name], name)
            for name in ("main_units", "land_units", "unit_set_to_unit_junctions")}
    groups = classes(data, tables)
    assert groups["cavalry"] < groups["racing"]
    assert KEEPERS in groups["missile"] and "wh_main_emp_art_mortar" in groups["guns"]
    assert "wh_main_vmp_mon_fell_bats" in groups["flying"]
    assert groups["melee"].isdisjoint(groups["missile"] | groups["racing"] | groups["guns"])
    links = tables["unit_set_to_unit_junctions"]
    for group, roster in groups.items():
        assert roster and roster <= units
        assert Counter(r[4] for r in links if r[5] == "ulu_taught_" + group) == Counter(roster)
    for name, (group, stat, _, _) in FILTERS.items():
        actual = Counter(r for r in tables["effect_bonus_value_unit_record_junctions"] if r[1] == "ulu_local_" + name)
        assert actual == Counter(("unit_stat_bonus_" + stat, "ulu_local_" + name, u) for u in groups[group])
    for name, (group, stats, _, _) in ARMY_STATS.items():
        assert {r[0] for r in tables["effect_bonus_value_ids_unit_sets"] if r[1:] == (
            "ulu_" + name, "ulu_taught_" + group)} == set(stats)
    for name, (group, kind, stat, _, _) in ABILITIES.items():
        link = "ulu_" + name + "_units"
        assert (link, stat, "ulu_taught_" + group) in tables[f"unit_set_{kind}_junctions"]
        assert any(r[1:] == ("ulu_" + name, link) for r in tables[f"effect_bonus_value_unit_set_{kind}_junctions"])
    print("PASS  Native orders, ranks and character traits. No training purchases or retired grants.")
    check_keepers(tables, texts)


def check_keepers(t, texts):
    def row(table, key=KEEPERS, index=0):
        result, = (r for r in t[table] if r[index] == key)
        return result
    main = row("main_units", index=14)
    assert main[1] == 1 and main[6] == main[12] == 120 and main[13:16] == (1200, KEEPERS, 300)
    group = row("mercenary_unit_groups", index=1)
    assert group[2:5] == (1, KEEPERS, True) and isclose(group[5], .1, rel_tol=1e-6)
    assert row("mercenary_pool_to_groups_junctions")[4] == "wh3_main_rogue_minor_cults"
    land = row("land_units", index=7)
    assert land[1] == "wh2_main_leather_40" and land[10:12] == (42, 36)
    assert land[38:41:2] == (24, 30)
    assert {a for a, k in t["unit_attributes_to_groups_junctions"] if k == KEEPERS} == {
        "unbreakable", "guerrilla_deploy", "mounted_fire_move", "hide_forest"}
    blade = row("melee_weapons", index=2)
    assert sum(blade[3:5]) == 32 and blade[12:15] == (1., True, None)
    bullet = row("projectiles")
    assert bullet[7] == 110 and bullet[28] == SILVER and bullet[35:37] == (1., True)
    assert {x[0] for x in t[UNIT_ABILITIES] if x[1] == KEEPERS} == {PYRE}
    ability = row("unit_special_abilities", PYRE)
    assert ability[1:6] == (30., 90., 2, 35., True) and ability[29] == FLAMES
    assert {(r[1], r[3:]) for r in t[PHASES] if r[2] == PYRE} == {
        (HALO, (True, True, False)), (FLAMES, (False, False, True))}
    assert row("special_ability_phases", SILVER, 2)[0] == 10.
    vortex = row("battle_vortexs", FLAMES, 11)
    assert vortex[2] == 1 and vortex[6] == vortex[10] == 35. and vortex[21] == 10 and vortex[26] == 3.
    stats = {(r[0], r[2]): round(r[1], 3) for r in t["special_ability_phase_stat_effects"]
             if r[0] in (HALO, FLAMES, SILVER)}
    assert stats == {(SILVER, "stat_melee_defence"): -5, (SILVER, "scalar_speed"): .85,
                     (HALO, "stat_resistance_all"): 15, (FLAMES, "stat_morale"): -10}
    assert ("immune_to_psychology", HALO, "positive") in t["special_ability_phase_attribute_effects"]
    assert "halve healing" in texts["ui_unit_bullet_point_enums_tooltip_" + SILVER]
    print("PASS  Keepers of the Pyre, missile-only contact, fire, aura masks, timings and recruitment.")


# Restrict changes relative to r2.8 to the twelve relevant sites. These sets
# deliberately include the old keys so an unexpected removal fails the comparison.
SITES = {"coach", "workshop", "dragon", "nest", "ice", "range", "pilgrims", "pit",
         "refugees", "anvil", "derby", "ribs"}
NEW_TABLES = set("""battle_animations_table battle_vortexs culture_to_battle_animation_tables
    effect_bonus_value_unit_set_special_ability_phase_junctions effect_bonus_value_unit_set_unit_ability_junctions
    effect_bonus_value_unit_set_unit_attribute_junctions missile_weapons projectiles
    special_ability_phases_to_additional_ui_effects_junctions ui_unit_bullet_point_enums
    ui_unit_bullet_point_unit_overrides unit_abilities_additional_ui_effects unit_set_special_ability_phase_junctions
    unit_set_unit_ability_junctions unit_set_unit_attribute_junctions""".split())
CHANGED = set("""battle_entities campaign_mercenary_unit_character_level_restrictions character_trait_levels
    character_traits effect_bonus_value_ids_unit_sets effect_bonus_value_unit_record_junctions
    land_units land_units_to_unit_abilites_junctions main_units melee_weapons mercenary_pool_to_groups_junctions
    mercenary_unit_groups special_ability_phase_attribute_effects special_ability_phase_stat_effects special_ability_phases
    special_ability_to_special_ability_phase_junctions trait_info trait_level_effects unit_abilities unit_attributes_groups
    unit_attributes_to_groups_junctions unit_description_historical_texts unit_description_short_texts
    unit_set_to_unit_junctions unit_sets unit_special_abilities unit_variants variants""".split())
TIPS = {"ulu_tip_" + k for k in """flasks decision_coach decision_workshop range pit_rank champions winner
    pit_training prize race_training_20 laps laps20 laps40 decision_derby vigil_training eyrie wyvern_training
    mammoth mammoth_training tusk gun_range gun_accuracy gun_damage gun_ammo barrage_waaagh chapel_training
    blades chivalry def_shot poison wef_ammo stalk race_training_40 ribbed chain_cast bones_cost forge duellists""".split()}
ADDED = {KEEPERS, SILVER, PYRE, FLAMES, HALO, "ulu_passive_sanctified_silver", "ulu_right_coach"}
ADDED.update("ulu_" + k for k in (*LESSONS, *ARMY_STATS, *ABILITIES))
ADDED.update("ulu_training_" + k for k in ORDERS)
ADDED.update("ulu_local_" + k for k in FILTERS)
ADDED.update("ulu_taught_" + k for k in ("guns", "flying", "missile", "melee", "racing", "cavalry"))
REMOVED = {f"effect_bundles_localised_{suffix}_{k}" for suffix in ("title", "description") for k in OLD}
REMOVED.update(("effects_description_ulu_tip_gun_accuracy", "effects_description_ulu_tip_gun_range",
                "effects_additional_tooltip_details_localised_description_ulu_tip_flasks"))


def touched_row(name, row):
    if name in ("effect_bundles", "effect_bundles_to_effects_junctions") and row[0] in OLD:
        return True
    if name == "building_effects_junction":
        if row[:3] == ("ulu_remains_1", "wh_main_effect_public_order_base", "foreign_building_to_province_unseen"):
            assert row[3:5] == (5., 5.)
            return True
        return row[1] in TIPS and row[0] in {"ulu_" + k + "_1" for k in (*ORDERS, "remains", "pit")}
    if name in ("effects", "effects_additional_tooltip_details") and row[0] in TIPS:
        return True
    return any(k in ADDED for k in row)


def touched_text(k):
    if k in ORDER_TEXT or k == "ulu_training_title":
        return True
    if any(k.endswith("_" + key) for key in ADDED | TIPS):
        return True
    if k.startswith(("building_short_description_texts_", "building_chains_")):
        return k.split("_ulu_")[-1].removesuffix("_1") in SITES | {"charter_def", "charter_wef", "remains"}
    if k.startswith("incidents_localised_description_ulu_"):
        return k.split("_ulu_")[1].removeprefix("intro_") in SITES | {"thawed", "splinter", "champion"}
    if k.startswith(("campaign_payload_ui_details_description_", "cdir_events_dilemma_choice_details_localised_choice_title_")):
        return re.fullmatch(r"(anvil|artillery|coach|derby|dragon(_no1)?|hatch|refugees_(def|wef)|ribs|workshop(_no0)?)(FIRST|SECOND)",
                            k.split("_ulu_")[-1]) is not None
    return False
