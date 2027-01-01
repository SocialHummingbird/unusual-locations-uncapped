"""Location 20. Two distinct Wardancer units, six army abilities and three paired assaults."""

from pathlib import Path

from locations import MASQUE, ECHOES, WARDANCERS
from sixth_records import ABILITIES, PHASES

ART = Path(__file__).resolve().parents[1] / "art/wardancers"
TITLE = "Loec’s Last Masque (Wardancers)"
STORY = ("No one has seen the dancers put on their masks. Only the very quick have seen them take them off.")
AURA, BOUND, FADE = "ulu_captivating_dance", "ulu_loec_bound", "ulu_loec_fade"
SPELLS = {
    "earth": ("Earth Blood", "wh2_dlc16_spell_bound_earth_blood", 3,
              "Restores hit points to friendly units in the target area."),
    "thorns": ("Shield of Thorns", "wh_dlc05_spell_bound_shield_of_thorns", 3,
               "A tangle of thorns springs up around the target, striking back at its attackers."),
    "dwellers": ("The Dwellers Below", "wh3_main_spell_bound_the_dwellers_below", 2,
                 "Roots drag the foe beneath the earth."),
    "despair": ("Dance of Despair", "wh3_main_cataclysm_shadow_dance_of_despair", 1,
                "A pall of despair settles on enemies in the target area."),
    "renewal": ("Storm of Renewal", "wh3_main_cataclysm_life_storm_of_renewal", 1,
                "A great tide of life magic restores allies in the target area."),
    "encore": ("Loec’s Encore", "wh3_dlc25_army_abilities_summon_miners", 1,
               "Summons a unit of spectral Wardancers for 60 seconds. While fighting in melee, "
               "the dancers reduce the melee defence, speed and leadership of enemies within 30 metres."),
}

# Every entry below supplies 19 ordinary regiments. The general is added by
# create_force_with_general. Put a siege attacker in the leading army.
INVASIONS = {
    "chaos": ("wh_main_chs_chaos_qb", "wh_main_chs_lord",
              ((1, "wh_main_chs_art_hellcannon"), (5, "wh_main_chs_inf_chaos_warriors_0"),
               (3, "wh_main_chs_inf_chaos_warriors_1"), (5, "wh_main_chs_inf_chaos_marauders_1"),
               (2, "wh_main_chs_cav_chaos_knights_0"), (2, "wh_main_chs_mon_chaos_spawn"),
               (1, "wh_main_chs_mon_giant")),
              ((5, "wh3_main_kho_inf_bloodletters_0"), (4, "wh3_main_nur_inf_plaguebearers_0"),
               (4, "wh3_main_sla_inf_daemonette_0"), (4, "wh3_main_tze_inf_blue_horrors_0"),
               (2, "wh3_main_tze_inf_pink_horrors_0"))),
    "nagash": ("wh_main_vmp_vampire_counts_qb", "wh_main_vmp_master_necromancer",
               ((2, "wh_main_vmp_mon_varghulf"), (5, "wh_main_vmp_inf_grave_guard_0"),
                (4, "wh_main_vmp_inf_grave_guard_1"), (3, "wh_main_vmp_cav_black_knights_0"),
                (3, "wh_main_vmp_mon_crypt_horrors"), (2, "wh_main_vmp_mon_vargheists")),
               ((5, "wh_main_vmp_inf_skeleton_warriors_1"), (4, "wh_main_vmp_inf_zombie"),
                (4, "wh_main_vmp_inf_grave_guard_0"), (2, "wh_main_vmp_mon_vargheists"),
                (2, "wh_dlc02_vmp_cav_blood_knights_0"), (2, "wh_main_vmp_mon_crypt_horrors"))),
    "skaven": ("wh2_main_skv_skaven_qb", "wh2_main_skv_warlord",
               ((2, "wh2_main_skv_art_plagueclaw_catapult"), (1, "wh2_main_skv_art_warp_lightning_cannon"),
                (5, "wh2_main_skv_inf_stormvermin_1"), (4, "wh2_main_skv_inf_clanrat_spearmen_1"),
                (4, "wh2_main_skv_inf_plague_monks"), (3, "wh2_main_skv_mon_rat_ogres")),
               ((3, "wh2_main_skv_mon_rat_ogres"), (4, "wh2_main_skv_inf_stormvermin_0"),
                (4, "wh2_main_skv_inf_clanrats_1"), (3, "wh2_main_skv_inf_night_runners_0"),
                (3, "wh2_main_skv_inf_plague_monks"), (2, "wh2_main_skv_inf_skavenslave_slingers_0"))),
}


def armies(data):
    factions = {r[0] for r in data["factions"]}
    lords = {r[0] for r in data["agent_subtypes"]}
    units = {r[14] for r in data["main_units"]}
    lines = []
    for key, (stem, lord, *forces) in INVASIONS.items():
        hosts = [stem + str(n) for n in range(1, 4)]
        assert set(hosts) <= factions and lord in lords
        args = ['hosts={' + ','.join(f'"{k}"' for k in hosts) + '}', f'lord="{lord}"']
        for force in forces:
            roster = [k for count, k in force for _ in range(count)]
            assert len(roster) == 19 and set(roster) <= units, (key, set(roster) - units)
            args.append('"' + ','.join(roster) + '"')
        lines.append(key + '={' + ','.join(args) + '}')
    return '    dance.invasions = {' + ',\n        '.join(lines) + '}'


def add_regiment(t, loc, data, main, land):
    from seventh_records import row

    # Compare at equal rank. More punch on the charge, less staying power.
    # Preserve the ordinary total of 36 weapon damage and +12 vs infantry.
    main[32] = False
    land[4], land[10], land[11] = 36, 44, 32
    weapon = row(data, "melee_weapons", land[16], 2)
    weapon[2], weapon[3], weapon[4], weapon[13] = MASQUE, 18, 18, True
    land[16] = MASQUE
    t["melee_weapons"].append(tuple(weapon))
    t["variants"].append((MASQUE, None, MASQUE, None, 1., 1., 0., None))
    # CA stores B, G, R in that order. A factionless soldier row fixes the
    # three dyes on every head, torso and leg combination, as for native RoRs.
    t["unit_variants_colours"].append(
        (None, 38, 27, 43, 27, 21, 27, "soldier", 212, 236, 252, 63742001, MASQUE, None))
    t["ui_unit_bullet_point_unit_overrides"].extend(
        (key, MASQUE) for key in ("anti_infantry", "dodge", "forest_stalker", "wardance"))
    t["unit_sets"].append((MASQUE, False, -1, -1, None))
    t["unit_set_to_unit_junctions"].append((False, None, None, None, MASQUE, MASQUE))
    t["effects"].append(("ulu_loec_rank", "experience.png", 0, "experience.png", "campaign", True))
    t["effect_bonus_value_ids_unit_sets"].append(("mercenary_unit_xp_mod", "ulu_loec_rank", MASQUE))
    loc["effects_description_ulu_loec_rank"] = "Recruit rank: %+n for Loec’s Last Masque"


def add_echoes(t, loc, data):
    from seventh_records import row

    # Ethereal units use zero armour and 55% physical resistance. Keep the
    # Wardancer rig and both swords. No agent, campaign permission or pool.
    main = row(data, "main_units", WARDANCERS[0], 14)
    land = row(data, "land_units", main[5], 7)
    weapon = row(data, "melee_weapons", land[16], 2)
    main[5] = main[14] = land[7] = land[16] = weapon[2] = ECHOES
    main[13], main[15], main[19], main[32] = 0, 0, False, False
    land[1], land[28], land[42] = "wh_main_body_0", ECHOES, 55
    weapon[13] = True
    t["melee_weapons"].append(tuple(weapon))
    t["unit_attributes_groups"].append((ECHOES,))
    t["unit_attributes_to_groups_junctions"].extend((a, ECHOES) for a in ("unbreakable", "ignore_trees", "strider"))
    t["ui_unit_bullet_point_unit_overrides"].extend((a, ECHOES) for a in ("ethereal", "unbreakable", "anti_infantry"))
    t["variants"].append((ECHOES, None, ECHOES, None, 1., 1., 0., None))
    t["unit_variants"].append((None, ECHOES, ECHOES, ECHOES, ECHOES))
    t["unit_variants_colours"].append(
        (None, 195, 217, 125, 115, 107, 35, "soldier", 183, 237, 218, 63742002, ECHOES, None))
    for col, kind in [(6, "historical"), (20, "short")]:
        land[col] = ECHOES
        table = f"unit_description_{kind}_texts"
        t[table].append((ECHOES,))
        loc[table + "_text_" + ECHOES] = "The dead have one more dance in them."
    t["main_units"].append(tuple(main))
    t["land_units"].append(tuple(land))
    loc["land_units_onscreen_name_" + ECHOES] = "Spectral Wardancers"


def powers(t, loc, data):
    from seventh_records import row, f32

    def ability(key, title, source, desc, number):
        ui = row(data, "unit_abilities", source)
        spec = row(data, "unit_special_abilities", source)
        ui[0], ui[3], ui[10] = key, None, None
        spec[0], spec[19], spec[38] = key, 63742100 + number, None
        loc["unit_abilities_onscreen_name_" + key] = title
        loc["unit_abilities_tooltip_text_" + key] = desc
        return ui, spec

    for n, (short, (title, source, uses, desc)) in enumerate(SPELLS.items()):
        key = "ulu_loec_" + short
        ui, spec = ability(key, title, source, desc, n)
        ui[1], ui[7], ui[9] = True, False, "army"
        spec[3], spec[9], spec[14], spec[22], spec[23], spec[30] = uses, 0., -1., None, 0., 0.
        if short == "encore":
            ui[2], spec[21] = key, ECHOES
            # The UI reads the active time, not the summon’s unbinding phase.
            # Show the actual lifetime and omit the redundant one-use cooldown.
            spec[1], spec[2], spec[12], spec[17], spec[27] = 60., 0., False, 1., None
        t["unit_abilities"].append(tuple(ui))
        t["unit_special_abilities"].append(tuple(spec))
        for index, phase, owner, _, friendly, hostile in data[PHASES]:
            if owner == source:
                t[PHASES].append((index, phase, key, False, friendly, hostile))
        effect = key + "_charge"
        t["army_special_abilities"].append((key, key, 63742200 + n, False))
        t["effects"].append((effect, "general_ability.png", 0, "general_ability.png", "battle", True))
        t["effect_bonus_value_military_force_ability_junctions"].append(("enable", effect, key))
        loc["effects_description_" + effect] = title + f" ({uses} per battle)"

    # A continuously refreshed enemy-only aura, invalidated as soon as the
    # dancers leave combat. No scripted application to individual opponents.
    src = "wh_dlc04_lord_passive_aura_of_dark_majesty"
    name = "The Captivating Dance"
    ui, spec = ability(AURA, name, src, "While the Wardancers fight, their enemies cannot look away.", 10)
    ui[2], spec[4] = "wh_dlc05_unit_abilities_woven_mist", 30.
    t["unit_abilities"].append(tuple(ui))
    t["unit_special_abilities"].append(tuple(spec))
    t[ABILITIES].append((AURA, ECHOES, "*"))
    t["special_ability_to_invalid_usage_flags"].append(("out_of_melee", AURA))
    phase = row(data, "special_ability_phases", src, 2)
    phase[2], phase[21] = AURA, False
    t["special_ability_phases"].append(tuple(phase))
    loc["special_ability_phases_onscreen_name_" + AURA] = name
    t[PHASES].append((1, AURA, AURA, False, False, True))
    t["special_ability_phase_stat_effects"].extend([
        (AURA, -12., "stat_melee_defence", "add"), (AURA, f32(.7), "scalar_speed", "mult"),
        (AURA, -10., "stat_morale", "add")])

    # Native unbinding starts at arrival. The battle listener also expires
    # any models that survive its final damage tick in combat.
    src = "wh2_dlc16_unit_passive_unbinding_dryads"
    name = "The Last Refrain"
    ui, spec = ability(BOUND, name, src, "These spirits return to the woods after 60 seconds.", 11)
    # The internal removal phase otherwise advertises millions of points
    # of damage as if the dancers could inflict it on other units.
    ui[8] = ui[11] = True
    spec[1] = 61.
    t["unit_abilities"].append(tuple(ui))
    t["unit_special_abilities"].append(tuple(spec))
    t[ABILITIES].append((BOUND, ECHOES, "*"))
    wait = row(data, "special_ability_phases", src, 2)
    wait[0], wait[2] = 60., BOUND
    end = row(data, "special_ability_phases", "wh_main_unit_passive_unbinding_critical", 2)
    end[0], end[2], end[9:12] = 1., FADE, (f32(.1), 10000, 500)
    for i, values in enumerate((wait, end), 1):
        t["special_ability_phases"].append(tuple(values))
        t[PHASES].append((i, values[2], BOUND, True, False, False))
        loc["special_ability_phases_onscreen_name_" + values[2]] = name


def files():
    yield "script/battle/mod/ulu_encore.lua", Path(__file__).with_name("encore.lua").read_bytes()
    for p in sorted((ART / "ui").rglob("*.png")):
        yield p.relative_to(ART).as_posix(), p.read_bytes()
    from wardancer_models import models
    yield from models()
