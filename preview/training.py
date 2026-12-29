"""Native recruitment terms and permanent teaching traits for Unusual Locations."""

from collections import defaultdict
from typing import NamedTuple

ARMY = "character_to_force_own"
SELF = "character_to_character_own"
FIRE = ("wh2_main_effect_character_stat_enable_flaming_attacks", SELF, 1)
MAGIC = ("wh_main_effect_character_stat_enable_magic_attacks", SELF, 1)
COURAGE = ("wh_main_effect_attribute_enable_immune_to_psychology", ARMY, 1)
RANGE = ("ulu_gun_reach", ARMY, 5)


class Lesson(NamedTuple):
    title: str
    place: str
    story: str
    effects: tuple


LESSONS = {
    "vigil": Lesson("Keepers of the Vigil", "the Black Coach’s Remains",
        "Three men taught the company how to stand watch. None of them slept.",
        (FIRE, MAGIC, COURAGE, ("wh_main_effect_force_stat_magic_resistance", ARMY, 15))),
    "vigil_hero": Lesson("Keepers of the Vigil", "the Black Coach’s Remains",
        "Never approach a grave without a light.", (FIRE, MAGIC)),
    "dwarfen_tuition": Lesson("Dwarfen Tuition", "a Dwarfen Engineers’ Workshop",
        "Measure twice. Fire once. Measure the distance to the bits that are left.",
        (RANGE, ("ulu_gun_reload", ARMY, 10))),
    "raised_amongst_wyverns": Lesson("Raised Amongst Wyverns", "a Wyvern eyrie",
        "Nothing teaches the value of a good head start quite like a hungry Wyvern.",
        (("ulu_eyrie_speed", ARMY, 20),)),
    "seen_bigger": Lesson("Seen Bigger", "the Mammoth Graveyard",
        "He has seen what lies beneath the ice. This one’s only half the size.",
        (COURAGE, ("wh3_dlc29_effect_force_stat_bonus_vs_large", ARMY, 5))),
    "goblinoid_ballistics": Lesson("Goblinoid Ballistics", "a Long Range Waaagh!",
        "The gunners have been issued with bigger charges and considerably longer fuses.",
        (RANGE, ("ulu_gun_impact", ARMY, 10), ("ulu_gun_blast", ARMY, 30))),
    "blessed_lances": Lesson("Blessed Lances", "a Grail Chapel",
        "Every lance is dipped in the waters of the chapel font.",
        (("ulu_lance_magic", ARMY, 1),)),
    "pit_fighter": Lesson("Pit Fighter", "a Greenskin Fightin’ Pit",
        "The last drill of the day is always fought without rules.",
        (("ulu_melee_frenzy", ARMY, 1),)),
    "pit_fighter_hero": Lesson("Pit Fighter", "a Greenskin Fightin’ Pit",
        "The bell rang three minutes ago. Nobody dares step in.",
        (("wh_dlc08_effect_ability_enable_frenzy", SELF, 1),)),
    "druchii_fletching": Lesson("Druchii Fletching", "a Dark Elf Quarter",
        "The fletchers were very particular about which end to hold.",
        (("ulu_missile_poison", ARMY, 1),)),
    "forest_ways": Lesson("Forest Ways", "a Wood Elf Quarter",
        "By the time the first arrow lands the archers have already moved on.",
        (("ulu_missile_stalk", ARMY, 1), ("ulu_missile_vanguard", ARMY, 1))),
    "race_steward": Lesson("Race Steward", "a Snotling Derby",
        "The first lesson is to get out of the way.", (("ulu_racing_speed", ARMY, 20),)),
    "circuit_master": Lesson("Master of the Circuit", "a Proper Circuit",
        "There’s a knack to taking the last bend on one wheel.", (("ulu_racing_speed", ARMY, 40),)),
}

# Kind, active building, Lord trait, Hero trait. Selection is made once at recruitment.
TEACHERS = (
    ("coach", "remains", "vigil", "vigil_hero"),
    ("workshop", "workshop", "dwarfen_tuition", None),
    ("workshop", "guild", "dwarfen_tuition", None),
    ("nest", "eyrie", "raised_amongst_wyverns", None),
    ("ice", "thaw", "seen_bigger", None),
    ("range", "waaagh", "goblinoid_ballistics", None),
    ("pilgrims", "chapel", "blessed_lances", None),
    ("pit", "pit", "pit_fighter", "pit_fighter_hero"),
    ("refugees", "charter_def", None, "druchii_fletching"),
    ("refugees", "charter_wef", None, "forest_ways"),
    ("derby", "derby", "race_steward", None),
    ("derby", "racing", "race_steward", None),
    ("derby", "circuit", "circuit_master", None),
)

# WH3 snapshots these stats from a supplying region when the player places a
# local order. "Accuracy" changes base projectile damage. It cannot be used to
# make guns less accurate. Leave the global stat thresholds to the game.
ARMOUR = "wh3_dlc24_unit_stat_bonus_armour"
SMITH = ((ARMOUR, 10), ("wh3_dlc24_unit_stat_bonus_weapon", 10))
RACE = (("ulu_local_racing_charge", 25),)
ORDERS = {
    "keep": (("wh3_dlc24_unit_stat_bonus_attack", 10), ("wh3_dlc24_unit_stat_bonus_defence", 10)),
    "eyrie": (("ulu_local_flying_charge", 25),),
    "thaw": (("wh3_cp1_unit_stat_bonus_morale", 10),),
    "waaagh": (("ulu_local_gun_ammo", 20),),
    "chapel": (("ulu_local_cavalry_charge", 30),),
    "charter_def": (("ulu_local_arrow_damage", 20),),
    "charter_wef": (("ulu_local_arrow_ammo", 20),),
    "anvil": SMITH,
    "smiths": SMITH,
    "derby": RACE,
    "racing": RACE,
    "circuit": (("ulu_local_racing_charge", 50),),
    "bones": ((ARMOUR, 8 * 3),),
}

# Recruitment stat IDs are valid in the unit-record junction, not the
# unit-set junction used by a commanding character.
FILTERS = {
    "flying_charge": ("flying", "charge", "charge.png", "Charge bonus for flying units"),
    "gun_ammo": ("guns", "ammunition", "ammunition.png", "Ammunition for artillery units"),
    "cavalry_charge": ("cavalry", "charge", "charge.png", "Charge bonus for cavalry units"),
    "arrow_damage": ("missile", "accuracy", "ranged_damage.png", "Base missile damage for missile infantry"),
    "arrow_ammo": ("missile", "ammunition", "ammunition.png", "Ammunition for missile infantry"),
    "racing_charge": ("racing", "charge", "charge.png", "Charge bonus for cavalry and chariot units"),
}

# Use a single selector per stat, including the two components of each artillery hit.
ARMY_STATS = {
    "gun_reach": ("guns", ("range_mod",), "accuracy.png", "Range: %+n% for artillery units"),
    "gun_reload": ("guns", ("reload",), "icon_stat_reload_time_force.png", "Reload skill: %+n% for artillery units"),
    "gun_impact": ("guns", ("missile_damage_mod_mult", "missile_damage_ap_mod_mult"),
                   "ranged_damage.png", "Missile damage: %+n% for artillery units"),
    "gun_blast": ("guns", ("missile_explosion_damage_mod_mult", "missile_explosion_damage_ap_mod_mult"),
                  "ranged_damage.png", "Explosive damage: %+n% for artillery units"),
    "eyrie_speed": ("flying", ("mod_land_movement_battle",), "battle_movement.png", "Speed: %+n% for flying units"),
    "lance_magic": ("cavalry", ("unit_is_magical",), "magical_attacks.png", "Magical Attacks for cavalry units"),
    "racing_speed": ("racing", ("mod_land_movement_battle",), "battle_movement.png",
                     "Speed: %+n% for cavalry and chariot units"),
}

ABILITIES = {
    "melee_frenzy": ("melee", "unit_ability", "wh_main_unit_passive_frenzy",
                     "general_ability.png", "Frenzy for melee infantry units"),
    "missile_poison": ("missile", "special_ability_phase", "wh_main_unit_contact_poison",
                       "phase_posion.png", "Poison Attacks for missile infantry units"),
    "missile_stalk": ("missile", "unit_attribute", "stalk",
                      "attribute_stalk.png", "Stalk for missile infantry units"),
    "missile_vanguard": ("missile", "unit_attribute", "guerrilla_deploy",
                         "attribute_guerrilla_deploy.png", "Vanguard Deployment for missile infantry units"),
}


def classes(data, tables):
    """Resolve vanilla selectors and mod additions once, before building the campaign."""
    links = data["unit_set_to_unit_junctions"] + tables["unit_set_to_unit_junctions"]
    flying = {r[4] for r in links if r[4] and (r[5] == "flying_units" and not r[0]
                                               or r[5] == "all_units_excluding_flying" and r[0])}
    land = {row[7]: row[5] for row in data["land_units"] + tables["land_units"]}
    guns = [r for r in links if r[5] == "all_land_artillery"]
    assert guns and all(not any(r[:3]) for r in guns)
    result = defaultdict(set)
    for row in data["main_units"] + tables["main_units"]:
        caste, key = row[2], row[14]
        if row[4] or caste in ("lord", "hero") or not row[5]:
            continue
        kind = land.get(row[5], "")
        if "cavalry" in caste or "chariot" in caste or "chariot" in kind:
            result["racing"].add(key)
        if caste in ("melee_cavalry", "missile_cavalry", "monstrous_cavalry"):
            result["cavalry"].add(key)
        if caste in ("melee_infantry", "missile_infantry"):
            result[caste.split("_")[0]].add(key)
        if key in flying:
            result["flying"].add(key)
        if any(r[3] == kind or r[4] == key for r in guns):
            result["guns"].add(key)
    return result


def add_training(tables, loc, data):
    groups = classes(data, tables)
    for group, units in groups.items():
        key = "ulu_taught_" + group
        tables["unit_sets"].append((key, False, -1, -1, None))
        tables["unit_set_to_unit_junctions"].extend(
            (False, None, None, None, unit, key) for unit in sorted(units))

    def effect(key, icon, text, family="battle"):
        tables["effects"].append((key, icon, 120, icon, family, True))
        loc["effects_description_" + key] = text

    for name, (group, stat, icon, title) in FILTERS.items():
        key = "ulu_local_" + name
        effect(key, icon, title + ": %+n%", "campaign")
        tables["effect_bonus_value_unit_record_junctions"].extend(
            ("unit_stat_bonus_" + stat, key, unit) for unit in sorted(groups[group]))
    for name, (group, ids, icon, text) in ARMY_STATS.items():
        key = "ulu_" + name
        effect(key, icon, text)
        tables["effect_bonus_value_ids_unit_sets"].extend((kind, key, "ulu_taught_" + group) for kind in ids)
    for name, (group, kind, record, icon, text) in ABILITIES.items():
        key = "ulu_" + name
        effect(key, icon, text)
        link = key + "_units"
        tables["unit_set_" + kind + "_junctions"].append((link, record, "ulu_taught_" + group))
        activation = "active" if kind == "special_ability_phase" else "enable"
        tables["effect_bonus_value_unit_set_" + kind + "_junctions"].append((activation, key, link))

    for name, lesson in LESSONS.items():
        key = "ulu_" + name
        tables["trait_info"].append((key,))
        tables["character_traits"].append((key, 1, False, 1, "personality", 1, None, False))
        tables["character_trait_levels"].append((key, 1, key, 1))
        for stat, scope, amount in lesson.effects:
            tables["trait_level_effects"].append((key, stat, scope, amount))
        loc["character_trait_levels_onscreen_name_" + key] = lesson.title
        loc["character_trait_levels_colour_text_" + key] = lesson.story
        loc["character_trait_levels_explanation_text_" + key] = f"Recruited in a province with {lesson.place}."

    def assignment(role, trait):
        if not trait:
            return ""
        assert trait in LESSONS
        return f', {role}="ulu_{trait}"'

    rows = [f'{{kind="{kind}", phase="{phase}"' + assignment("lord", lord)
            + assignment("hero", hero) + "}" for kind, phase, lord, hero in TEACHERS]
    orders = []
    for phase, stats in ORDERS.items():
        key = "ulu_training_" + phase
        tables["effect_bundles"].append((key, "", "", "region", 1, "books_of_nagash.png", False, False, True))
        loc["effect_bundles_localised_title_" + key] = "Local recruitment"
        orders.append(phase + "={" + ",".join(f'{{"{s}",{n}}}' for s, n in stats) + "}")
    # Use the same unit selectors on a local offer as on the actual order.
    selectors = [group + "={" + ",".join(f'["{u}"]=true' for u in sorted(units)) + "}"
                 for group, units in sorted(groups.items())]
    offers = {"pit": "melee", "workshop": "guns", "guild": "guns"}
    for phase, stats in ORDERS.items():
        groups_for_order = {FILTERS[key.removeprefix("ulu_local_")][0] if key.startswith("ulu_local_")
                            else "all" for key, _ in stats}
        assert len(groups_for_order) == 1
        offers[phase] = groups_for_order.pop()
    return ("    batch.lessons = {" + ", ".join(rows) + "}\n"
            "    batch.orders = {" + ", ".join(orders) + "}\n"
            "    batch.offers = {" + ", ".join(f'{k}="{g}"' for k, g in offers.items()) + "}\n"
            "    batch.trainees = {" + ",\n        ".join(selectors) + "}\n"
            "    fourth.artillery = batch.trainees.guns")
