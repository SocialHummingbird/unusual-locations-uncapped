"""The Landing Ground's regiment. The regiment and the regional strike have separate charges."""

from pathlib import Path

from locations import BELLRINGERS
from sixth_records import ABILITIES

ART = Path(__file__).resolve().parents[1] / "art/bellringers"
BASE = "wh_main_dwf_veh_gyrocopter_1"
TITLE = "The Bellringers (Gyrocopters – Brimstone Guns)"
STORY = "The village still has no bell. At six each morning, the squadron obliges."
BOMB = "wh_main_unit_abilities_gyrocopter_bomb"
DROP = "ulu_bellringers_drop"
HINTS = "unit_abilities_to_additional_ui_effects_juncs"
FLAGS = "special_ability_to_invalid_usage_flags"


def add_regiment(t, loc, data, main, land):
    from seventh_records import row

    main[32] = False
    land[38] = 48
    # Use the installed Brimstone aircraft and animation. Only this uniform
    # receives the deep red, bell bronze and pale brass colours (BGR).
    shape = row(data, "variants", "wh_dwf_gyrocopter_brimstone")
    t["variants"].append((BELLRINGERS, *shape[1:]))
    t["unit_variants_colours"].append(
        (None, 28, 22, 132, 55, 125, 198, "soldier", 109, 185, 228, 63742303, BELLRINGERS, None)
    )
    t["ui_unit_bullet_point_unit_overrides"].extend(
        (key, BELLRINGERS) for key in ("armoured", "flaming_attacks", "weak_anti_armour", "death_from_above")
    )
    t["unit_sets"].append((BELLRINGERS, False, -1, -1, None))
    t["unit_set_to_unit_junctions"].append((False, None, None, None, BELLRINGERS, BELLRINGERS))
    t["effects"].append(("ulu_bellringers_rank", "experience.png", 0, "experience.png", "campaign", True))
    loc["effects_description_ulu_bellringers_rank"] = "Recruit rank: %+n for The Bellringers"
    t["effect_bonus_value_ids_unit_sets"].append(("mercenary_unit_xp_mod", "ulu_bellringers_rank", BELLRINGERS))

    # Replace the inherited two-use activation. Retain the vanilla payload,
    # icon, targeting, deployment and airborne requirements.
    ui = row(data, "unit_abilities", BOMB)
    ui[0] = DROP
    spec = row(data, "unit_special_abilities", BOMB)
    spec[0], spec[3], spec[19] = DROP, 4, 63742304
    t["unit_abilities"].append(tuple(ui))
    t["unit_special_abilities"].append(tuple(spec))
    t[FLAGS].extend((flag, DROP) for flag, ability in data[FLAGS] if ability == BOMB)
    t[HINTS].extend((DROP, tip) for ability, tip in data[HINTS] if ability == BOMB)
    t[ABILITIES].remove((BOMB, BELLRINGERS, "*"))
    t[ABILITIES].append((DROP, BELLRINGERS, "*"))
    loc["unit_abilities_onscreen_name_" + DROP] = "Gyrocopter Bomb"
    loc["unit_abilities_tooltip_text_" + DROP] = "Drop bombs on the enemy directly below the Gyrocopters."


def files():
    card = "ui/units/icons/" + BELLRINGERS + ".png"
    yield card, (ART / card).read_bytes()
