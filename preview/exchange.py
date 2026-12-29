"""The Carrion Exchange. A wagon buys one surviving standard or its value in gold."""

from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

PRICE = 1500
ART = Path(__file__).resolve().parents[1] / "art/batch-01"
TITLE = "Those Are Our Colours"
STORY = ("The battlefield salvagers are preparing to depart. Amongst the contents of their wagons, "
         "your quartermaster has discovered a considerable quantity of arms and armour bearing the "
         "marks of your own soldiery.\n\nMost galling of all, they have offered to sell him back his regimental colours.")


@dataclass(frozen=True)
class Standard:
    key: str
    name: str
    story: str
    summary: str
    effects: tuple

    @property
    def icon(self):
        return f"ui/campaign ui/ancillaries/ulu_{self.key}.png"


# Stable order. Each remaining digit in the campaign save names one standard.
STANDARDS = (
    Standard("last_stand", "The Standard of the Last Stand",
             "The standard was found standing upright amongst the corpses of an entire regiment. "
             "Judging by the number of dead horses surrounding it, they sold their lives dearly.",
             "Expert Charge Defence and Charge Reflection",
             (("wh_main_effect_attribute_enable_expert_charge_defence", 1),
              ("wh3_main_effect_attribute_enable_charge_reflection", 1))),
    Standard("butchers_colours", "The Butcher’s Colours",
             "The original colours of this standard are a matter of some debate. "
             "Attempts to wash it have thus far proved unsuccessful.",
             "+15 Bonus vs Infantry and +10 Leadership",
             (("wh_main_effect_character_stat_bonus_vs_infantry", 15),
              ("wh_main_effect_character_stat_leadership", 10))),
    Standard("marksman", "The Marksman’s Pennant",
             "Recovered from a position some considerable distance behind the battlefield. "
             "Its previous owners appear to have left in rather a hurry.",
             "+20% range and +20% reload time reduction",
             (("wh_main_effect_character_stat_range", 20),
              ("wh_main_effect_character_stat_reload_time_reduction", 20))),
)


def sale(count):
    return ("Sell the remaining spoils", f"Gain {PRICE * count:,} gold. The salvagers depart.")


def offers():
    # Only reachable combinations. Each accepted standard consumes one wagon.
    for size in (3, 2, 1):
        for ids in combinations("123", size):
            choices = []
            for i in ids:
                item = STANDARDS[int(i) - 1]
                choices.append((item.name, item.summary + ". Costs one wagon."))
            for count in range(1, size + 1):
                story = STORY if size == 3 else "The quartermaster has retrieved the standard. The salvagers are still waiting for your instructions."
                wagons = "1 wagon" if count == 1 else f"{count} wagons"
                sell = ("Sell the remaining spoils", f"Sell {wagons} for {PRICE * count:,} gold. The salvagers depart.")
                yield f"exchange_{count}_{''.join(ids)}", ("exchange", TITLE, story, *choices, sell)


def add_standards(tables, loc):
    for item in STANDARDS:
        key = "ulu_" + item.key
        banner, bundle = key + "_banner", key + "_bundle"
        tables["ancillary_types"].append((key, item.icon))
        tables["ancillary_info"].append((key,))
        # As on the native War Banner, both uniqueness flags must be off for
        # transfers from the faction pool. The saved offer enforces one pick.
        tables["ancillaries"].append((key, key, ".", True, False, False, 1, 0, 9999, None, None,
                                      False, False, False, "general", 16, 30, 30, 50, True, None,
                                      banner, 80, 0, "banner", False, False, False, "all"))
        tables["ancillary_to_included_agents"].append((key, "general"))
        tables["banners"].append((banner, bundle))
        tables["banners_permitted_unit_sets"].append((banner, "all_units"))
        tables["effect_bundles"].append((bundle, "", item.name, "character", 1, "public_order.png", True, False, True))
        for effect, value in item.effects:
            tables["effect_bundles_to_effects_junctions"].append(
                (bundle, effect, "character_to_character_own_banner", value, "start_turn_completed"))
        loc["ancillaries_onscreen_name_" + key] = item.name
        loc["ancillaries_colour_text_" + key] = item.story
        loc["effect_bundles_localised_title_" + bundle] = item.name
        loc["effect_bundles_localised_description_" + bundle] = item.story
    keys = ",".join('"ulu_' + item.key + '"' for item in STANDARDS)
    return f"    batch.standards = {{{keys}}}\n    batch.wagon_price = {PRICE}"


def images():
    return {item.icon: (ART / item.icon).read_bytes() for item in STANDARDS}
