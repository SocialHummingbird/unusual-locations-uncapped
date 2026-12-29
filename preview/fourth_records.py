"""Resolve the campaign's faction set and unit references against the installed game."""
from locations import KEEPERS, TRAM, LAPS, WITNESSES, PATRONS, FERAL, WYVERN, COMMUNITIES

PRIZES = {
    "coach": (KEEPERS, "Keepers of the Pyre"),
    "tram": (TRAM, "The Last Tram to Nuln"),
    "derby": (LAPS, "Da Last Lap Ladz"),
    "altar": (WITNESSES, "The Witnesses"),
    "nest": (WYVERN, "The Crag-Eater"),
    "tank": ("wh2_dlc13_emp_veh_steam_tank_ror_0", "The Emperor’s Wrath"),
    "ice": ("wh_pro04_nor_mon_war_mammoth_ror_0", "Soulcrusher"),
    "field": ("wh_dlc04_vmp_veh_claw_of_nagash_0", "The Claw of Nagash"),
    "maw": ("wh3_twa08_ogr_mon_stonehorn_0_ror", "The Snowhorn of Mourn"),
    "pit": ("wh_dlc06_grn_inf_krimson_killerz_0", "Krimson Killerz"),
    **{"company_"+k: (c.regiment, c.title) for k, c in COMMUNITIES.items()},
    "market": ("wh_dlc04_emp_inf_stirlands_revenge_0", "Stirland’s Revenge"),
    "runaway": ("wh_pro04_chs_art_hellcannon_ror_0", "The Soul of Damnation"),
}


def records(tables, loc, data):
    def effect(key, icon, description):
        tables["effects"].append((key, icon, 1, icon, "campaign", True))
        loc["effects_description_" + key] = description

    # The diplomacy junction takes individual faction keys. Resolve cultures,
    # subcultures and explicit exceptions instead of approximating with Order.
    cultures = {row[0]: row[1] for row in data["cultures_subcultures"]}
    members, excluded = set(), set()
    for culture, faction, remove, group, sub, _ in data["faction_set_items"]:
        if group == "FavouredCorruptionNone":
            target = excluded if remove else members
            for row in data["factions"]:
                if row[0] == faction or row[2] == sub or (culture and cultures[row[2]] == culture):
                    target.add(row[0])
    junctions = tables["effect_bonus_value_faction_junctions"]
    effect("ulu_untainted_friends", "diplomacy.png", "Relations with factions that favour no corruption: %+n")
    for faction in sorted(members - excluded):
        junctions.append(("diplomatic_mod", "ulu_untainted_friends", faction))
    chaos = {r[4] for r in data["faction_set_items"] if r[3] == "chaos_invasion_chaos_alligned_all" and not r[2]}
    assert None not in chaos and "wh3_main_sc_nur_nurgle" in chaos
    effect("ulu_ruinous_friends", "diplomacy.png", "Relations with Chaos-aligned factions %+n")
    for faction in data["factions"]:
        if faction[2] in chaos:
            junctions.append(("diplomatic_mod", "ulu_ruinous_friends", faction[0]))
    for key, stat, units, label in [
        ("foot_rank", "unit_xp_mod", "infantry_units", "Infantry recruit rank %+n"),
        ("horse_rank", "unit_xp_mod", "cavalry_units", "Cavalry recruit rank %+n"),
        ("horse_pay", "upkeep_mod", "cavalry_units", "Cavalry upkeep %+n%")]:
        effect("ulu_"+key, "experience.png", label)
        tables["effect_bonus_value_ids_unit_sets"].append((stat, "ulu_"+key, units))
    # On this build the disease record uses attrition_plague (8%).
    effect("ulu_virulence", "attrition.png", "Disease attrition intensity %+n%")
    tables["effect_bonus_value_attrition_record_junctions"].append(("disease", "damage_mod", "ulu_virulence"))
    effect("ulu_progress_favour", "growth.png", "Favours earned %n of 3")
    effect("ulu_progress_champion", "experience.png", "Pit recruits %n of 3")
    effect("ulu_progress_due", "experience.png", "The next local melee infantry unit will be the champion")
    effect("ulu_progress_return", "attrition.png", "Nurgle return weight ×%n in this province when eligible")
    for key, (_, name, faction, _) in PATRONS.items():
        effect("ulu_patron_" + key, "diplomacy.png", "Relations with " + name + ": %+n")
        junctions.append(("diplomatic_mod", "ulu_patron_" + key, faction))

    # Separate campaign and battle keys keep the two garrison beasts ordinary.
    # Refer to the installed variant and card by key.
    main = list(next(row for row in data["main_units"] if row[14] == FERAL))
    land = list(next(row for row in data["land_units"] if row[7] == main[5]))
    skin = next(row for row in data["unit_variants"] if row[2] == land[7] and not row[0])
    main[1], main[5], main[14], main[32], main[44] = 1, WYVERN, WYVERN, True, True
    land[7] = WYVERN
    land[10] += 8
    land[11] += 8
    land[12] += 10
    main[19], main[35], main[37] = True, True, 1
    tables["campaign_mercenary_unit_character_level_restrictions"].append((1, WYVERN, None))
    tables["units_to_groupings_military_permissions"].append((WYVERN, "wh_main_group_greenskins"))
    tables["main_units"].append(tuple(main))
    tables["mercenary_unit_groups"].append((100., WYVERN, 1, WYVERN, True, 0.10000000149011612, 0))
    tables["land_units"].append(tuple(land))
    tables["unit_variants"].append((None, WYVERN, WYVERN, skin[3], skin[4]))
    loc["land_units_onscreen_name_" + WYVERN] = "The Crag-Eater (Feral Wyvern)"
    tables["unit_set_to_unit_junctions"].append((False, None, None, None, WYVERN, "flying_units"))
    tables["unit_set_to_unit_junctions"].append((False, None, None, None, WYVERN, "wh2_main_ror_units_all"))
    # Give the UI a pool definition without unlocking it in a playable roster.
    tables["mercenary_pool_to_groups_junctions"].append((WYVERN, 0, 63732033, "wh_dlc04_emp_units_of_renown_pool",
                                                        "wh3_main_rogue_minor_cults", None, None))
    for key, (unit, title) in PRIZES.items():
        effect("ulu_right_" + key, "unit_capacity.png", "Unit capacity: %+n for " + title)
        tables["effect_bonus_value_unit_record_junctions"].append(("unit_cap", "ulu_right_" + key, unit))

    for k, text in {
        "tolls": "Bell tolls %n of 13", "price": "Demolition cost %n gold",
        "taint": "Skaven corruption %n of 100", "eggs": "Eggs hatched %n of 3",
        "places": "Places laid %n of 12", "roll": "Regiments mustered %n of 4",
    }.items():
        effect("ulu_progress_" + k, "growth.png", text)
    tables["projectile_bombardments"].append((
        2., "ulu_steam_cannon", 4, "wh3_emp_steam_tank_cannon_ball_exploding", 6., 1.,
        "off_map", None, 200, None, 150, False, True))
