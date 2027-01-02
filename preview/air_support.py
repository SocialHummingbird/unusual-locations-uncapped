"""Triggered bombardments and permanent rewards for the third batch."""

CHAR = "character_to_character_own"
ARMY = "character_to_force_own_alt_text"
TRAITS = {
    "ulu_beyond": ("Beyond the Door", "Knows a short cut through a place that should not exist.",
                   [("wh_main_effect_agent_action_success_chance", CHAR, 15),
                    ("wh3_main_effect_winds_of_magic_pool_cap", ARMY, 20)]),
    "ulu_nearly": ("Nearly There", "The answer is on the tip of one of its tongues.",
                   [("wh_main_effect_technology_research_points", "character_to_faction", 10),
                    ("wh2_main_effect_grant_immortality_hero", CHAR, 1)]),
    "ulu_inquisitor": ("The Last Three Names", "A trail of smoke and empty cult houses.",
                       [("wh_main_effect_agent_action_success_chance", CHAR, 30),
                        ("wh_main_effect_agent_action_cost_mod", CHAR, -50)]),
    "ulu_tunnel": ("Through the Rat Runs", "The runners never heard the pursuit.",
                   [("wh_main_effect_attribute_enable_stalk", CHAR, 1),
                    ("wh_main_effect_attribute_enable_vanguard_deployment", CHAR, 1)]),
    "ulu_shattered": ("Oath of the Shattered Altar", "Every blade in the host rang as the altar split.",
                      [("wh_main_effect_force_stat_enable_magic_attacks", ARMY, 1),
                       ("wh_main_effect_force_stat_magic_resistance", ARMY, 15)]),
    "ulu_answered": ("The Answering Voice", "The voice has never fallen silent.",
                     [("wh_main_effect_character_stat_weapon_strength", CHAR, 30),
                      ("wh2_main_effect_ability_enable_regeneration", CHAR, 1),
                      ("wh2_dlc10_effect_attribute_enable_rampage", CHAR, 1)]),
    "ulu_pyre": ("Keeper of the Pyre", "The next roll call will be a short one.",
                 [("wh2_main_effect_character_stat_enable_flaming_attacks", CHAR, 1),
                  ("wh_main_effect_character_stat_melee_attack", CHAR, 15),
                  ("wh2_dlc13_effect_morale_versus_vmp_cst_tmb", ARMY, 10)]),
    "ulu_convoy": ("The Last Convoy", "There is always room for one more on the wagon.", []),
    "ulu_toast": ("A Round of XXXXXX", "They slept for two days. They have feared nothing since.",
                  [("wh2_main_effect_ability_enable_regeneration", CHAR, 1),
                   ("wh_main_effect_attribute_enable_immune_to_psychology", ARMY, 1)]),
    "ulu_hunter": ("The Second Ghorgon", "There was room on the cairn for two skulls.",
                   [("wh_main_effect_character_stat_bonus_vs_large", CHAR, 20),
                    ("wh_main_effect_attribute_enable_causes_terror", CHAR, 1)]),
    "ulu_tamer": ("The Last Ticket", "Nobody has asked for a refund.",
                  [("wh_main_effect_character_stat_bonus_vs_large", CHAR, 25),
                   ("wh_main_effect_attribute_enable_causes_fear", CHAR, 1)]),
    "ulu_bird": ("A Bird in Hand", "The difficult part is persuading it to stay away.",
                 [("ulu_bird_charge", CHAR, 1)]),
}
# New abilities point to the game's existing bombardment records. The ordinary
# pilot's bomb drops under the aircraft, so the ground crews need a target picker.
STRIKES = (
    ("gyro", "Gyrocopter Bomb", "wh3_dlc25_unit_abilities_gyrocopter_grenade",
     "wh_main_unit_abilities_gyrocopter_grenade", 2, "Call in a bombing run over the target."),
    ("loft", "Pigeon Bomb", "wh3_dlc25_character_abilities_pigeon_bomb",
     "wh3_dlc25_character_abilities_pigeon_bomb", 3, "Release a pigeon carrying an explosive charge."),
    ("bird", "Pigeon Bomb", "wh3_dlc25_character_abilities_pigeon_bomb",
     "wh3_dlc25_character_abilities_pigeon_bomb", 1, "Send the bird you brought from the loft."),
    ("steam", "Steam Cannon", "ulu_steam_cannon", "wh3_dlc25_army_abilities_spirit_barrage", 3,
     "Fire a salvo from the stranded Steam Tank."),
    *((key, "Doom Diver Strike", "wh2_dlc15_army_abilities_doom_diver_strike",
       "wh2_dlc15_army_abilities_doom_diver_strike", uses, "Signal the pilots to dive.")
      for key, uses in (("diver", 2), ("greenskin", 3))),
    ("maw", "The Maw", None, "wh3_main_spell_great_maw_the_maw", 1,
     "Call up the Great Maw beneath the enemy without spending Winds of Magic."),
)


def air_support(tables, loc):
    for key, (title, story, effects) in TRAITS.items():
        tables["trait_info"].append((key,))
        tables["character_traits"].append((key, 1, False, 1, "personality", 1, None, False))
        tables["character_trait_levels"].append((key, 1, key, 1))
        tables["trait_level_effects"].extend((key, *row) for row in effects)
        loc["character_trait_levels_onscreen_name_" + key] = title
        loc["character_trait_levels_colour_text_" + key] = story
        loc["character_trait_levels_explanation_text_" + key] = (
            "Shared a cask of Bugman’s XXXXXX with the troops." if key == "ulu_toast" else
            "Destroyed the Beastlord’s army and fulfilled a fallen Slayer’s oath." if key == "ulu_hunter" else
            "Destroyed the missing Beastmaster’s army." if key == "ulu_tamer" else
            "Recruited in a province with a Pigeon Loft." if key == "ulu_bird" else story
        )

    for i, (kind, name, payload, icon, uses, story) in enumerate(STRIKES):
        ability, effect = "ulu_strike_" + kind, "ulu_" + kind + "_charge"
        personal = kind == "bird"
        tables["effects"].append((effect, "general_ability.png", 101, "general_ability.png", "battle", True))
        loc["effects_description_" + effect] = f"{name} ({uses} per battle)"
        tables["unit_abilities"].append((ability, personal, icon, None, "wh_type_bombardment", None,
                                         "wh_main_anc_group_uncommon", True, False,
                                         "active" if personal else "army", None, False))
        spec = {"s": "", "f": 0., "d": 0., "o": None, "?": False, "q": 0, "i": 0}
        from records import SCHEMA
        row = [spec[t] for t in SCHEMA["unit_special_abilities"][1]]
        row[:4] = ability, 12.0 if i else 2.0, 30.0, uses
        row[12:15] = personal, True, 200.0 if personal else -1.0
        row[19:21] = 63738100 + i, payload
        row[25:27] = ["wh_army_abilities_generic_bombardment"] * 2
        row[32:34] = "aoe_bombardment", "wh_group_unit"
        row[35], row[37], row[43], row[57], row[58] = "vo_battle_special_ability_generic_response", 100., True, True, -1.
        row[60], row[61], row[63], row[65] = "damage_aoe", 2, 1., True
        if kind == "maw":
            row[1], row[25], row[26], row[29], row[32] = 10., "wh_abilities_generic_explosion", "wh_abilities_generic_explosion", icon, "aoe_ap"
            unit = list(tables["unit_abilities"][-1])
            unit[4] = "wh_type_explosion"
            tables["unit_abilities"][-1] = tuple(unit)
        tables["unit_special_abilities"].append(tuple(row))
        if personal:
            tables["effect_bonus_value_unit_ability_junctions"].append((effect, "enable", ability))
        else:
            tables["army_special_abilities"].append((ability, ability, 63738200 + i, False))
            tables["effect_bonus_value_military_force_ability_junctions"].append(("enable", effect, ability))
        loc["unit_abilities_onscreen_name_" + ability] = name
        loc["unit_abilities_tooltip_text_" + ability] = story

    for kind, label in {
        "receipts": "+%n gold at the start of your turn",
        "bill": "−%n gold at the start of your turn",
        "joints": "Joints roasted %n/3", "stock": "Maneaters (Ogre Pistols) waiting %n",
        "paid": "Gold collected %n/2,000", "learned": "[[col:yellow]]Technologies completed %n/3[[/col]]",
        "broods": "Broods ready %n/3", "risk": "[[col:yellow]]%n% chance of an event at the start of your turn.[[/col]]",
    }.items():
        key = "ulu_progress_" + kind
        tables["effects"].append((key, "growth.png", 1, "growth.png", "campaign", kind not in ("bill", "risk")))
        loc["effects_description_" + key] = label
