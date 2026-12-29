"""The Second Muster's Lord-only, transferable retinue item."""

from pathlib import Path

ART = Path(__file__).resolve().parents[1] / "art/batch-01"
KEY = "ulu_quartermasters_ledger"
NAME = "The Quartermaster’s Ledger"
ICON = f"ui/campaign ui/ancillaries/{KEY}.png"
EFFECTS = (
    ("wh_main_effect_force_all_campaign_replenishment_rate", 10),
    ("wh_main_effect_force_all_campaign_recruitment_cost_all", -20),
    ("wh_dlc05_effect_building_global_recruitment_duration", -1),
)


def add(tables, loc):
    tables["ancillary_types"].append((KEY, ICON))
    tables["ancillary_info"].append((KEY,))
    # Award once in the campaign script. Leave the general retinue slot
    # transferable, including when the inventory is opened by another Lord.
    tables["ancillaries"].append((KEY, KEY, ".", True, False, False, 1, 0, 9999, None, None,
                                  False, False, False, "general", 1, 1, 50, 75, True, None, None,
                                  100, 0, "follower", False, False, False, "all"))
    tables["ancillary_to_included_agents"].append((KEY, "general"))
    tables["ancillary_to_effects"].extend((KEY, effect, "character_to_force_own_alt_text", value)
                                          for effect, value in EFFECTS)
    loc["ancillaries_onscreen_name_" + KEY] = NAME
    loc["ancillaries_colour_text_" + KEY] = (
        "Some of the names have been crossed out several times. Others have been added in remarkably fresh ink.")
    loc["ancillary_info_ancillary_description_" + KEY] = "Dismiss the Grave Guard at The Second Muster."
