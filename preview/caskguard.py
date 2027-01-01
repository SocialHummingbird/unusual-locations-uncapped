"""The Caskguard, supplied by the surviving inn at location 21."""

from pathlib import Path

from locations import CASKGUARD, RANGERS
from sixth_records import ABILITIES, PHASES

ART = Path(__file__).resolve().parents[1] / "art/caskguard"
BASE = RANGERS[0]
TITLE = "The Caskguard (Bugman’s Rangers)"
STORY = "They swore the cask would reach the brewery unopened. Nobody mentioned the contents of their hip flasks."
ROUND = "ulu_on_the_house"
WINE = "wh2_dlc16_item_abilities_berry_wine"
BREW = "wh_dlc06_unit_passive_liquid_fortification"


def add_regiment(t, loc, data, main, land):
    from seventh_records import f32, row

    # The roster builder retains the Ranger attribute group, crossbow, axe,
    # shield, animations and Liquid Fortification. These are pre-rank stats.
    main[32] = False
    land[11], land[12], land[38] = 44, 85, 16
    t["variants"].append((CASKGUARD, None, CASKGUARD, None, 1.0, 1.0, 0.0, None))
    # Regiment colours are stored in BGR order. Never use the owner's dyes.
    t["unit_variants_colours"].append(
        (None, 41, 79, 26, 39, 24, 119, "soldier", 75, 166, 218, 63742301, CASKGUARD, None)
    )
    t["ui_unit_bullet_point_unit_overrides"].extend(
        (key, CASKGUARD) for key in ("charge_reflector_vs_large", "fast_dwarf", "stalk", "vanguard_deployment")
    )

    t["unit_sets"].append((CASKGUARD, False, -1, -1, None))
    t["unit_set_to_unit_junctions"].append((False, None, None, None, CASKGUARD, CASKGUARD))
    t["effects"].append(("ulu_caskguard_rank", "experience.png", 0, "experience.png", "campaign", True))
    loc["effects_description_ulu_caskguard_rank"] = "Recruit rank: %+n for The Caskguard"
    t["effect_bonus_value_ids_unit_sets"].append(("mercenary_unit_xp_mod", "ulu_caskguard_rank", CASKGUARD))

    # Start from a single friendly unit ability. The recipient may already
    # be at its healing cap and still benefit from being Unbreakable.
    ui = row(data, "unit_abilities", WINE)
    ui[0] = ui[2] = ROUND
    ui[7] = False
    spec = row(data, "unit_special_abilities", WINE)
    spec[0:6] = ROUND, 20.0, 90.0, 2, 0.0, False
    spec[14], spec[16], spec[19] = 35.0, True, 63742302
    spec[33], spec[35] = "wh_group_potion", "vo_battle_special_ability_generic_response"
    spec[44], spec[57] = False, False
    t["unit_abilities"].append(tuple(ui))
    t["unit_special_abilities"].append(tuple(spec))
    t[ABILITIES].append((ROUND, CASKGUARD, "*"))
    t["special_ability_to_invalid_target_flags"].extend(
        (flag, ROUND) for flag in ("unit_is_large", "unit_is_commander_class", "unit_is_artillery_or_war_machine")
    )
    # These are the phase's recipients, independent of the ability's
    # targeting cursor. Only the selected ally receives the round.
    t[PHASES].append((1, ROUND, ROUND, False, True, False))
    # Percentage healing once each second. No resurrection, vigour change
    # or casting resource, and all three effects end together.
    phase = row(data, "special_ability_phases", BREW, 2)
    phase[0], phase[2], phase[18], phase[22], phase[27] = 20.0, ROUND, "wh_main_generic_hp_regen", False, f32(0.004)
    t["special_ability_phases"].append(tuple(phase))
    t["special_ability_phase_stat_effects"].append((ROUND, 0.75, "scalar_speed", "mult"))
    t["special_ability_phase_attribute_effects"].append(("unbreakable", ROUND, "positive"))
    loc["unit_abilities_onscreen_name_" + ROUND] = "On the House!"
    loc["special_ability_phases_onscreen_name_" + ROUND] = "On the House!"
    loc["unit_abilities_tooltip_text_" + ROUND] = (
        "A measure of Bugman’s finest can restore a fighting spirit. Walking in a straight line is another matter."
    )


def files():
    import caskguard_models

    for path in sorted((ART / "ui").rglob("*.png")):
        yield path.relative_to(ART).as_posix(), path.read_bytes()
    yield from caskguard_models.models()
