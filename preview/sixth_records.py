"""Native Unusual Location garrisons and three independent named defenders."""

from pathlib import Path
from xml.etree import ElementTree as ET
from locations import JUDY, KNIGHT, LUNA, LOCATIONS, OUTCOMES

GROUP = "wh3_main_rogue_minor_cults"
PERMISSIONS = "units_to_groupings_military_permissions"
ABILITIES = "land_units_to_unit_abilites_junctions"
LORES = "special_ability_groups_to_units_junctions"
PHASES = "special_ability_to_special_ability_phase_junctions"
SPELLS = "special_ability_groups_to_unit_abilities_junctions"
DEFENDERS = {
    KNIGHT: ("The Black Grail Knight", "wh_dlc07_brt_cha_green_knight_0", []),
    JUDY: ("Judy", "wh_main_brt_cha_damsel_0", [
        "wh_main_spell_heavens_" + spell for spell in
        ("harmonic_convergence", "curse_of_the_midnight_wind", "urannons_thunderbolt", "comet_of_casandora")]),
    LUNA: ("Luna", "wh3_main_sla_cha_alluress_slaanesh_0", [
        "wh3_main_spell_slaanesh_" + spell for spell in
        ("lash_of_slaanesh", "acquiescence", "hysterical_frenzy", "slicing_shards")]),
}


SPELL_NAMES = {
    "harmonic_convergence": "Harmonic Convergence",
    "curse_of_the_midnight_wind": "Curse of the Midnight Wind",
    "urannons_thunderbolt": "Urannon’s Thunderbolt",
    "comet_of_casandora": "Comet of Casandora",
    "lash_of_slaanesh": "Lash of Slaanesh",
    "acquiescence": "Acquiescence",
    "hysterical_frenzy": "Hysterical Frenzy",
    "slicing_shards": "Slicing Shards",
}


def spellbook(tables, loc, data, key, source, spells):
    # A garrison unit has no campaign skill points to unlock ordinary spells.
    # Give these two units their own four unlocked spells. Keep their Winds
    # costs, casting targets, phases and projectiles from the installed game.
    origin = next(group for group, unit, _ in data[LORES] if unit == source)
    book = list(next(row for row in data["special_ability_groups"] if row[0] == origin))
    book[0], book[11] = key + "_lore", 63738400 + (key == LUNA)
    tables["special_ability_groups"].append(tuple(book))
    tables[LORES].append((book[0], key, 0))
    loc["special_ability_groups_onscreen_name_" + book[0]] = "Heavens" if key == JUDY else "Slaanesh"
    for n, spell in enumerate(spells):
        ability = "ulu_" + spell
        name = next(title for suffix, title in SPELL_NAMES.items() if spell.endswith("_" + suffix))
        row = list(next(r for r in data["unit_abilities"] if r[0] == spell))
        row[0], row[1], row[3] = ability, False, None
        tables["unit_abilities"].append(tuple(row))
        rules = list(next(r for r in data["unit_special_abilities"] if r[0] == spell))
        rules[0], rules[19] = ability, 63738500 + 10 * (key == LUNA) + n
        tables["unit_special_abilities"].append(tuple(rules))
        for order, phase, original, *options in data[PHASES]:
            if original == spell:
                tables[PHASES].append((order, phase, ability, *options))
        tables[SPELLS].append((book[0], ability))
        loc["unit_abilities_onscreen_name_" + ability] = name


def defenders(tables, loc, data):
    # WH3 filters the building panel through the slot's owning group. Only
    # associate existing defenders with the non-playable minor-cult manager.
    units = {unit for place in LOCATIONS + OUTCOMES for unit in place.units}
    missing = {(unit, GROUP) for unit in units}.difference(data[PERMISSIONS])
    tables[PERMISSIONS].extend(sorted(missing))
    for key, (title, base, spells) in DEFENDERS.items():
        main = list(next(row for row in data["main_units"] if row[14] == base))
        land = list(next(row for row in data["land_units"] if row[7] == main[5]))
        source = land[7]
        skin = next(r for r in data["unit_variants"] if r[2] == source and not r[0])
        shape = next(r for r in data["variants"] if r[0] == skin[3])
        # Keep the installed skeleton, mount, attribute group and weapons.
        # The new unit has its own cap, card, model assembly and display name.
        main[1], main[5], main[14], main[25] = -1, key, key, None
        land[7] = key
        tables["main_units"].append(tuple(main))
        tables["land_units"].append(tuple(land))
        tables["variants"].append((key, None, key, None, *shape[4:7], None))
        tables["unit_variants"].append((None, key, key, key, key))
        loc["land_units_onscreen_name_" + key] = title
        if spells:
            spellbook(tables, loc, data, key, source, spells)
        inherited = {a for a, unit, restriction in data[ABILITIES] if unit == source and restriction == "*"}
        for ability in sorted(inherited):
            tables[ABILITIES].append((ability, key, "*"))


# Original loadouts reference components supplied by the installed game.
ARMOUR = "hu1/emp/emp_knights_reiksguard/emp_reiksguard_morr_"
BRET = "hu1/brt/brt_props/"
CASTER = "hu1b/brt/brt_damsel/brt_damsel_"
DAE = "hu16/dae/dae_daemonette_herald/dae_daemonette_"
PARTS = {
    KNIGHT: {"head": ARMOUR+"head_04", "body": ARMOUR+"torso_02", "legs": ARMOUR+"legs_01",
             "crest": "hu1/brt/brt_grail_knights/head/brt_grail_knights_crest_03",
             "weapon_2": BRET+"brt_green_knight_sword_01", "shield": "#emp_knights_morr_shields_set1"},
    JUDY: {"head": CASTER+"head_02", "body": CASTER+"body_01",
           "weapon_2": "#brt_lords_sword_1h_set1", "weapon_5": BRET+"brt_damsel_staff_1h_04"},
    LUNA: {"body": DAE+"herald_body_01", "head": DAE+"alluress_head_05",
           "claw_left": DAE+"alluress_claw_left_01", "claw_right": DAE+"alluress_claw_right_02",
           "accessories": DAE+"alluress_accessories_03"},
}


def files():
    art = Path(__file__).resolve().parents[1] / "art/batch-06/ui/units/icons"
    props = {"weapon_2": "be_prop_1", "shield": "be_prop_2", "weapon_5": "be_prop_5"}
    for key, parts in PARTS.items():
        root = ET.Element("VARIANT_MESH")
        for slot, path in parts.items():
            node = ET.SubElement(root, "SLOT", name=slot)
            if slot in props:
                node.set("attach_point", props[slot])
            if path.startswith("#"):
                ET.SubElement(node, "VARIANT_MESH_REFERENCE",
                              definition=f"VariantMeshes/VariantMeshDefinitions/{path[1:]}.VariantMeshDefinition")
            else:
                ET.SubElement(node, "VARIANT_MESH", model=f"VariantMeshes/wh_variantmodels/{path}.wsmodel")
        yield f"variantmeshes/variantmeshdefinitions/{key}.variantmeshdefinition", ET.tostring(root)
        yield f"ui/units/icons/{key}.png", (art / f"{key}.png").read_bytes()
