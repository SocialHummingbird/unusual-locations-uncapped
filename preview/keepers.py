"""Keepers of the Pyre. The pistol owns the contact effect, never the swordsman."""

from locations import KEEPERS
from sixth_records import ABILITIES, PHASES
from pyre_brand import ANIMATION, BADGES, equipment

BASE = "wh_dlc04_emp_inf_free_company_militia_0"
TITLE = "Keepers of the Pyre"
STORY = ("The priests insist that the fire must never go out. "
         "The Witch Hunter has suggested taking some of it with them.")
SILVER = "ulu_sanctified_silver"
PYRE = "ulu_light_the_pyre"
FLAMES = "ulu_pyre_flames"
HALO = "ulu_pyre_ward"


def add_keepers(t, loc, data, main, land):
    from seventh_records import row, f32

    main[6] = main[12] = 120
    main[8] = 1200
    land[1], land[9] = "wh2_main_leather_40", KEEPERS
    land[8] = ANIMATION
    t["battle_animations_table"].append((ANIMATION, "humanoid01"))
    t["culture_to_battle_animation_tables"].append((ANIMATION, "wh_main_emp_empire"))
    land[10:13] = 42, 36, 85
    entity = row(data, "battle_entities", "wh_dlc04_infantry_free_company_blood_dismembers")
    entity[0] = KEEPERS
    t["battle_entities"].append(tuple(entity))
    sword = row(data, "melee_weapons", land[16], 2)
    sword[2:5] = KEEPERS, 24, 8
    sword[12:15] = 1., True, None
    t["melee_weapons"].append(tuple(sword))
    pistol = row(data, "missile_weapons", land[17])
    bullet = row(data, "projectiles", pistol[2])
    pistol[0] = pistol[2] = bullet[0] = KEEPERS
    bullet[2], bullet[7], bullet[28] = "small_arm_flaming", 110, SILVER
    bullet[35], bullet[36] = 1., True
    t["missile_weapons"].append(tuple(pistol))
    t["projectiles"].append(tuple(bullet))
    land[16] = land[17] = land[28] = KEEPERS
    land[38], land[40] = 24, 30
    t["unit_attributes_groups"].append((KEEPERS,))
    attrs = ("unbreakable", "guerrilla_deploy", "mounted_fire_move", "hide_forest")
    t["unit_attributes_to_groups_junctions"].extend((attr, KEEPERS) for attr in attrs)
    # Include conventional infantry technology, without attaching optional
    # ammunition swaps which would replace Sanctified Silver.
    for group in ("infantry_units", "emp_all", "emp_infantry", "emp_missile_infantry", "emp_freecompany"):
        t["unit_set_to_unit_junctions"].append((False, None, None, None, KEEPERS, group))
    t["variants"].append((KEEPERS, None, KEEPERS, None, 1., 1., 0., None))
    t["ui_unit_bullet_point_enums"].append((SILVER, "positive", 10, None))
    t["ui_unit_bullet_point_unit_overrides"].extend((point, KEEPERS) for point in
        ("hybrid", SILVER, "unbreakable", "fire_whilst_moving"))
    loc["ui_unit_bullet_point_enums_onscreen_name_" + SILVER] = "Sanctified Silver"
    loc["ui_unit_bullet_point_enums_tooltip_" + SILVER] = (
        "Pistol shots inflict −15% Speed and −5 Melee Defence for 10 seconds. "
        "Flaming Attacks halve healing received. Further hits refresh the duration.")

    # The game resolves a projectile's contact tooltip through the associated
    # passive. As with Dark Blood, never bind this as a melee or army passive.
    contact = "ulu_passive_sanctified_silver"
    template = "wh3_dlc24_unit_passive_dark_blood"
    icon = row(data, "unit_abilities", template)
    icon[0] = contact
    t["unit_abilities"].append(tuple(icon))
    ui = row(data, "unit_special_abilities", template)
    ui[0], ui[19] = contact, 63739510
    t["unit_special_abilities"].append(tuple(ui))
    t[PHASES].append((1, SILVER, contact, False, False, True))
    loc["unit_abilities_onscreen_name_" + contact] = "Sanctified Silver"
    loc["unit_abilities_tooltip_text_" + contact] = "These wounds will not close."

    source = "wh3_main_banner_abilities_banner_of_hellfire"
    ability = row(data, "unit_abilities", source)
    ability[0], ability[1], ability[7] = PYRE, False, False
    t["unit_abilities"].append(tuple(ability))
    t[ABILITIES].append((PYRE, KEEPERS, "*"))
    spec = row(data, "unit_special_abilities", source)
    # Check for targets every frame so units can enter and leave a moving ring.
    spec[:10] = PYRE, 30., 90., 2, 35., True, -1, -1, True, 0.
    spec[19] = 63739509
    spec[29] = FLAMES
    t["unit_special_abilities"].append(tuple(spec))
    loc["unit_abilities_onscreen_name_" + PYRE] = "Light the Pyre"
    loc["unit_abilities_tooltip_text_" + PYRE] = (
        "The flames follow the Keepers, striking nearby enemies every 3 seconds.")

    def phase(key, title, template, duration, friendly):
        effect = row(data, "special_ability_phases", template, 2)
        effect[:3] = float(duration), "positive" if friendly else "negative", key
        effect[21:23] = friendly, not friendly
        loc["special_ability_phases_onscreen_name_" + key] = title
        return effect

    silver = phase(SILVER, "Sanctified Silver", "wh_main_unit_contact_poison", 10, False)
    halo = phase(HALO, "Light the Pyre", "wh_main_unit_contact_poison", 30, True)
    flames = phase(FLAMES, "Light the Pyre", "wh3_main_item_passive_catalytic_kiln", 30, False)
    # Direct phase damage cannot be incendiary. Use a repeating, zero-force
    # circle around the caster for the hits and the phase for the morale loss.
    # The phase already supplies the flame particles on affected troops.
    flames[9:12] = 0., 0, 0
    t["battle_vortexs"].append((
        0, None, 1, 0, .5, 0., 35., True, 0., 0., 35., FLAMES, 1., True,
        "composite_scene/spells_and_abilities/empty.csc", 0., "target_centre", "1.ignore",
        None, 0., 0., 10, None, False, 0., None, 3., False, "circle", 0., 0., True, True, None, 0.))
    t["special_ability_phases"].extend(map(tuple, (silver, halo, flames)))
    t[PHASES].extend([(1, HALO, PYRE, True, True, False), (1, FLAMES, PYRE, False, False, True)])
    t["special_ability_phase_attribute_effects"].append(("immune_to_psychology", HALO, "positive"))
    # A flaming hit already halves healing for ten seconds. An additional
    # stat_healing_power multiplier of .5 stopped regeneration entirely.
    t["unit_abilities_additional_ui_effects"].append((SILVER, 1, "negative"))
    t["special_ability_phases_to_additional_ui_effects_junctions"].append((SILVER, SILVER))
    loc["unit_abilities_additional_ui_effects_localised_text_" + SILVER] = "Healing received: −50% while on fire"
    t["special_ability_phase_stat_effects"].extend([
        (SILVER, f32(.85), "scalar_speed", "mult"),
        (SILVER, -5., "stat_melee_defence", "add"),
        (HALO, 15., "stat_resistance_all", "add"),
        (FLAMES, -10., "stat_morale", "add"),
    ])


def files(folder=None):
    # These are equipment references on the stock human rig. No CA mesh,
    # material, texture or animation is distributed with the regiment.
    emp = "variantmeshes/wh_variantmodels/hu1/emp/"
    witch = emp + "emp_witch_hunter/"
    hats = "".join(f'<VARIANT_MESH model="{witch}head/emp_witch_hunter_head_0{i}.wsmodel"/>' for i in range(1, 6))
    coats = "".join(f'<VARIANT_MESH model="{witch}body/{body}_body_01.wsmodel"/>'
                    for body in ("emp_witch_hunter", "emp_witch_hunter_hertwig"))
    pistols = "".join(f'<VARIANT_MESH model="{emp}emp_props/emp_young_nobles_pistol_1h_0{i}.wsmodel"/>'
                      for i in (1, 2))
    brand = "variantmeshes/wh_variantmodels/hu3/chd/chd_props/chd_drazhoath_torch_1h_01.wsmodel"
    yield from equipment(folder)
    mesh = (f'<VARIANT_MESH><SLOT name="head">{hats}</SLOT><SLOT name="body">{coats}</SLOT>'
            f'<SLOT name="accessories"><VARIANT_MESH model="{BADGES}.wsmodel"/></SLOT>'
            f'<SLOT name="weapon_2" attach_point="be_prop_1"><VARIANT_MESH model="{brand}"/></SLOT>'
            f'<SLOT name="weapon_5" attach_point="be_prop_5">{pistols}</SLOT></VARIANT_MESH>')
    yield f"variantmeshes/variantmeshdefinitions/{KEEPERS}.variantmeshdefinition", mesh.encode()
