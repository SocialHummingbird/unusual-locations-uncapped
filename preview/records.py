"""Binary WH3 records shared by the pack builder and the independent checks."""

from io import BytesIO
from struct import calcsize, unpack

# WH3 9.0.6 tables. s = UTF-8, o = optional UTF-8, i/q = signed, f = float, ? = bool.
SCHEMA = {
    "ui_unit_bullet_point_enums": (4, "ssio"),
    "ui_unit_bullet_point_unit_overrides": (0, "ss"),
    "battle_animations_table": (0, "ss"),
    "culture_to_battle_animation_tables": (0, "ss"),
    "battle_vortexs": (20, "ioiifff?fffsf?sfssoffio?fof?sdd??of"),
    "unit_abilities_to_additional_ui_effects_juncs": (0, "ss"),
    "unit_abilities_additional_ui_effects": (3, "sis"),
    "special_ability_phases_to_additional_ui_effects_junctions": (0, "ss"),
    "campaign_effect_scopes": (2, "ssosso"),
    "effect_bonus_value_attrition_record_junctions": (0, "sss"),
    "unit_abilities": (17, "s?sosos??so?"),
    "unit_special_abilities": (74, "sffif?ii?fo???f??f?qoooffooooofoooosffooo????ooo?????oo???f?si?do?ooooo"),
    "army_special_abilities": (2, "ssq?"),
    "effect_bonus_value_military_force_ability_junctions": (0, "sss"),
    "effect_bonus_value_unit_ability_junctions": (0, "sss"),
    "unit_sets": (2, "s?iio"),
    "unit_set_to_unit_junctions": (1, "?oooos"),
    "character_traits": (3, "si?isio?"),
    "trait_info": (1, "s"),
    "character_trait_levels": (0, "sisi"),
    "trait_level_effects": (0, "sssf"),
    "effect_bonus_value_unit_record_junctions": (0, "sss"),
    "effect_bonus_value_ids_unit_sets": (0, "sss"),
    "unit_set_unit_attribute_junctions": (0, "sss"),
    "effect_bonus_value_unit_set_unit_attribute_junctions": (0, "sss"),
    "unit_set_unit_ability_junctions": (0, "sss"),
    "effect_bonus_value_unit_set_unit_ability_junctions": (0, "sss"),
    "unit_set_special_ability_phase_junctions": (0, "sss"),
    "effect_bonus_value_unit_set_special_ability_phase_junctions": (1, "sss"),
    "effect_bundles_to_effects_junctions": (3, "sssfs"),
    "building_units_allowed": (4, "ssiiio?"),
    "building_chain_availability_sets": (0, "ss"),
    "building_chain_set_items": (0, "o?so"),
    "building_chains": (10, "sooo?soio??"),
    "building_culture_variants": (5, "sooooo?o?o"),
    "building_effect_context_expressions": (2, "ss??"),
    "effects_additional_tooltip_details": (1, "sso"),
    "building_effects_junction": (0, "sssfffs"),
    "building_levels": (3, "ssiiiio??oo?o?fi?io?iioioi?"),
    "building_set_to_building_junctions": (0, "oos?"),
    "building_superchains": (0, "s"),
    "settlement_type_to_building_chains_junctions": (1, "ss?"),
    "slot_set_items": (2, "qssso"),
    "armed_citizenry_unit_groups": (0, "s"),
    "armed_citizenry_units_to_unit_groups_junctions": (0, "qiss"),
    "building_level_armed_citizenry_junctions": (1, "sqs"),
    "effects": (0, "soios?"),
    "effect_bundles": (4, "ssssis???"),
    "dilemmas": (3, "?ssss?oooo?"),
    "cdir_events_dilemma_choice_details": (4, "ssoo"),
    "cdir_events_dilemma_option_junctions": (1, "sqsos"),
    "cdir_events_dilemma_payloads": (0, "ssqsos"),
    "campaign_payload_ui_details": (2, "sosi"),
    "incidents": (7, "?ss?oo?of?"),
    "cdir_events_incident_option_junctions": (1, "qssos"),
    "slot_sets": (1, "soso"),
}

def read(data, fmt):
    return unpack("<" + fmt, data.read(calcsize("<" + fmt)))[0]


def string(data, wide=False):
    n = read(data, "H")
    return data.read(n*2 if wide else n).decode("utf-16-le" if wide else "utf-8")


REFERENCE = {
    # Historical comparisons only. The preview never emits purchase records.
    "unit_purchasable_effects_categories": (0, "ss"),
    "unit_purchasable_effects": (2, "sssso"),
    "unit_purchasable_effect_sets": (0, "ss?"),
    "faction_set_effect_bundles": (0, "sss"),
    "plague_effects": (2, "soooo"),
    "land_units": (54, "isisisssosiiiioisoissssoo?ffoiiisssfoiiiiiiiis????sssoooff??"),
    "mercenary_pool_to_groups_junctions": (3, "siisooo"),
    "mercenary_unit_groups": (3, "fsis?fi"),
    "main_units": (7, "oisi?siiioiiiisiooi?ssi?so?off?s?si??i??of?i?"),
    "agent_subtypes": (3, "s??oos?i????ooo??so??ioo?"),
    "faction_agent_permitted_subtypes": (1, "sss?"),
}


def read_table(blob, name):
    data = BytesIO(blob)
    version, layout = (SCHEMA | REFERENCE)[name]
    if data.read(4) == b"\xfd\xfe\xfc\xff":
        string(data, True)
    else:
        data.seek(0)
    if data.read(4) == b"\xfc\xfd\xfe\xff":
        assert read(data, "I") == version
    else:
        assert version == 0
        data.seek(-4, 1)
    assert read(data, "?")
    def field(kind):
        if kind == "s":
            return string(data)
        if kind == "o":
            return string(data) if read(data, "?") else None
        return read(data, kind)
    records = [tuple(field(k) for k in layout) for _ in range(read(data, "I"))]
    assert data.read() == b"", name
    return records




SCHEMA.update({
    **{key: REFERENCE[key] for key in ("main_units", "land_units", "mercenary_unit_groups")},
    "unit_variants": (5, "ossss"),
    "unit_variants_colours": (3, "oiiiiiioiiiqoo"),
    "mercenary_pool_to_groups_junctions": REFERENCE["mercenary_pool_to_groups_junctions"],
    "campaign_mercenary_unit_character_level_restrictions": (1, "iso"),
    "units_to_groupings_military_permissions": (0, "ss"),
    "projectile_bombardments": (7, "fsisffsoioi??"),
    "effect_bonus_value_faction_junctions": (0, "sss"),
    "effect_bonus_value_subculture_junctions": (0, "sss"),
})
REFERENCE.update({
    "effect_bonus_value_pooled_resource_factor_junctions": (0, "sss"),
    "faction_set_items": (1, "oo?soq"),
    "cultures_subcultures": (6, "ssioooo"),
    "factions": (6, "sqsssso?sfffffffffffffffffffffsosssfffsssooo?sssos?IIIIIII?ss"),
})
SCHEMA.update({
    "land_units_to_unit_abilites_junctions": (1, "sss"),  # CA spelling
    "special_ability_groups_to_units_junctions": (1, "ssi"),
    "special_ability_to_special_ability_phase_junctions": (2, "iss???"),
    "special_ability_groups_to_unit_abilities_junctions": (1, "ss"),
    "special_ability_groups": (11, "ssii?iiiso?qo?"),
    "variants": (6, "sooofffo"),
})

# WH3 9.0.6 hero, unit profiles and special abilities.
SCHEMA.update({
    "agent_subtypes": REFERENCE["agent_subtypes"],
    "ancillaries": (0, "sss???iiioo???siiii?ooiio???s"),
    "ancillary_info": (0, "s"),
    "ancillary_to_effects": (0, "sssf"),
    "ancillary_to_included_agents": (0, "ss"),
    "banners": (1, "ss"),
    "banners_permitted_unit_sets": (0, "ss"),
    "ancillary_types": (0, "ss"),
    "character_skill_node_sets": (0, "o?oso?oo"),
    "character_skill_node_set_items": (0, "ss?"),
    "character_skill_nodes": (6, "osoisioii?"),
    "character_skills": (5, "ssssi???fi"),
    "character_skill_level_details": (1, "oosisoi"),
    "character_skill_level_to_effects_junctions": (1, "sssif"),
    "character_skill_node_links": (3, "sisiiffs"),
    "character_skill_nodes_skill_locks": (0, "ssi"),
    "campaign_character_art_sets": (7, "osooo??off"),
    "campaign_character_arts": (0, "siiosooooooooqiii"),
    "battle_entities": (39, "ssfffffffffsfffffi??fffsfssfsiif?ffiooffi?o??offis?ffffo??"),
    "projectiles": (53, "sssosisiiifffii??ffffiiooof?ofiffoof???ioi????i????fo?ffos"),
    "missile_weapons": (12, "s?so??"),
    "melee_weapons": (25, "iisiifsooifff?oiifo?"),
    "unit_attributes_to_groups_junctions": (2, "so"),
    "unit_description_short_texts": (0, "s"),
    "unit_description_historical_texts": (0, "s"),
    "special_ability_phases": (44, "fsso??ffffii?ff?iooo???foo?ff?f"),
    "special_ability_phase_attribute_effects": (1, "sss"),
    "special_ability_phase_stat_effects": (3, "sfss"),
})
REFERENCE.update({"unit_attributes": (5, "s"), "unit_armour_types": (6,"iso")})
SCHEMA.update({
    "unit_attributes_groups":(0,"s"),
    "effect_bonus_value_battle_context_junctions": (0, "sss"),
    "special_ability_to_invalid_target_flags":(0,"ss"),
    "special_ability_to_invalid_usage_flags":(0,"ss"),
    "agent_uniforms":(10,"ssoooo"),
    "ancillaries_included_agent_subtypes":(0,"ss"),
    "battlefield_engines":(24,"oosssossooooooooosff"),
    "land_units_to_battle_personalities_junctions":(2,"ssssi?"),
    "unit_missile_weapon_junctions":(1,"ssqo"),
})
