"""Build the expanded standalone preview. Keep the original pack independent."""

from collections import defaultdict
from pathlib import Path
from struct import pack
from uuid import NAMESPACE_URL, uuid5
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import SCRIPT
from locations import (EFFECTS, LOCATIONS, OUTCOMES, BY_KEY, ATTRITION, ALIGNMENT, DAMAGE,
                       INVESTIGATION_COST, PAIRS, RECENT, CRYPT_RELATIONS)
from tooltips import add_tooltips, discovery, flavour
from events import DILEMMAS, INCIDENTS, BUNDLES, DANCE_PICTURES
from locations import BELLRINGERS, CASKGUARD, MASQUE, PREPARATION
import exchange
import ledger

OUTPUT = ROOT / "dist-preview" / "uncapped_unusual_locations.pack"
HERE = Path(__file__).resolve().parent

from records import SCHEMA
from air_support import air_support
from recruitment import DEFAULT_DATA, add_recruitment
from fourth_records import PRIZES
from locations import COMMUNITIES, WORKSHOP_IDLE, ENDOWMENT, TITHE, TRAINING, ABOMINATION, LOCKSMITH, CHALLENGE_WAIT

SETTLEMENTS = (
    "wh3_dlc23_chd_factory", "wh3_dlc23_chd_outpost", "wh3_dlc23_chd_tower",
    "wh3_dlc27_dechala_pleasure_palace", "wh3_dlc27_dechala_thrall_camp", "wh3_dlc27_dechala_war_pit",
    "wh3_dlc27_norsca_altars_kho", "wh3_dlc27_norsca_altars_nur", "wh3_dlc27_norsca_altars_sla",
    "wh3_dlc27_norsca_altars_tze", "wh3_dlc27_norsca_altars_und", "wh3_dlc27_norsca_core_settlement",
    "wh3_dlc29_nag_chambers", "wh3_dlc29_nag_cove", "wh3_dlc29_nag_mausoleum", "wh3_dlc29_nag_necropolis",
    "wh3_dlc29_woc_glottkin_garden_of_nurgle_major", "wh3_main_dae_khorne", "wh3_main_dae_nurgle",
    "wh3_main_dae_slaanesh", "wh3_main_dae_tzeentch",
)


def rows(folder=DEFAULT_DATA):
    tables = defaultdict(list)
    loc = {}
    scripts = []
    roster, symptoms, config = add_recruitment(tables, loc, folder)
    scripts.append(config)
    scripts.append(exchange.add_standards(tables, loc))
    ledger.add(tables, loc)
    scripts.append("    sixth.guards = {" + ",".join(x.key+"=true" for x in LOCATIONS+OUTCOMES if x.units) + "}")
    scripts.append("    fifth.symptoms = {" + ",".join('["'+key+'"]=true' for key in symptoms) + "}")
    air_support(tables, loc)
    # Track the host's enemies across a divided province. A separate effect on
    # each town would instead use each town's ruler to determine hostility.
    tables["campaign_effect_scopes"].append(("ulu_dragnet", "provincewide", "enemy", "region", "character", "any"))
    # The foreign slot belongs to the minor cults. Target the host province's
    # regions, without filtering for regions owned by the cult faction.
    tables["campaign_effect_scopes"].append(("ulu_shrine_income", "provincewide", "any", "foreign_building", "region", "any"))
    loc["campaign_effect_scopes_localised_text_ulu_shrine_income"] = "\n(local province)"
    chaos = sorted(row[2] for row in tables["effect_bonus_value_faction_junctions"] if row[1] == "ulu_ruinous_friends")
    scripts.append("    fifth.chaos = {" + ",".join('["'+key+'"]=true' for key in chaos) + "}")
    scripts.extend([
        '    fifth.origin = {' + ','.join(k+'="'+c.race+'"' for k,c in COMMUNITIES.items()) + '}',
        '    fourth.prizes = {' + ','.join(k+'="'+v[0]+'"' for k,v in PRIZES.items()) + '}',
        '    fourth.order = {' + ','.join('"'+k+'"' for k in PRIZES) + '}',
    ])
    scripts.append("    fifth.set_origins()")
    # The cask and menagerie pay their displayed amounts directly to the treasury.
    receipts = [f"{item.key}={amount}" for item in LOCATIONS for key, amount, *_ in item.effects
                if EFFECTS[key][0] == "ulu_progress_receipts"]
    scripts.append("    third.receipts = {" + ",".join(receipts) + "}")
    scripts.append(f'    third.bellringers = "{BELLRINGERS}"')
    scripts.append(f'    third.caskguard = "{CASKGUARD}"')
    scripts.append("    fourth.models = {" + ",".join(f'["{r[14]}"]={r[6]}'
                   for r in roster if r[6]>1) + "}")
    for item in LOCATIONS + OUTCOMES:
        chain = f"ulu_{item.key}"
        level = chain + "_1"
        group = chain + "_superchain"
        slot = f"wh3_main_slot_set_minor_cult_{item.id}"
        tables["building_superchains"].append((group,))
        tables["building_chains"].append((chain, None, None, "money", False, group, None, 1, None, True, True))
        tables["building_chain_availability_sets"].append((chain, "wh2_main_bas_rogue"))
        tables["building_chain_set_items"].append((chain, False, "wh3_main_minor_cults", None))
        tables["building_set_to_building_junctions"].append((chain, None, "wh2_main_set_landmark", False))
        tables["building_levels"].append((level, chain, 0, 1, item.cost, 0, None, False, False, None, None,
            False, "wh3_main_minor_cult", False, 0.0, 0, False, 1, None, True, 0, 0, None, 0, None, -1, False))
        tables["building_culture_variants"].append((level, "wh2_main_rogue", "wh_main_PLACEHOLDER",
            item.icon, None, None, False, level, True, None))
        for effect, amount, *condition in item.effects:
            tables["building_effects_junction"].append((level, *EFFECTS[effect], amount, amount, 0,
                                                        condition[0] if condition else ""))
        for settlement in SETTLEMENTS:
            tables["settlement_type_to_building_chains_junctions"].append((chain, settlement, False))
        tables["slot_sets"].append((slot, None, "MINOR_CULT", None))
        tables["slot_set_items"].append((item.id, "wh3_main_minor_cults", "foreign", slot, level))
        if item.units:
            tables["armed_citizenry_unit_groups"].append((level,))
            tables["building_level_armed_citizenry_junctions"].append((level, item.id, level))
            for i, unit in enumerate(item.units):
                tables["armed_citizenry_units_to_unit_groups_junctions"].append(
                    (item.id * 10 + i, 2000, unit, level))
        loc["building_chains_chain_tooltip_" + chain] = item.group
        loc["building_chains_encyclopedia_name_" + chain] = item.name
        loc["building_chains_encyclopedia_description_" + chain] = flavour(item)
        loc["building_culture_variants_name_" + level + "wh2_main_rogue"] = item.name
        loc["building_short_description_texts_short_description_" + level] = flavour(item)
        scripts.append(f'    slots.{item.key} = "{slot}"')
        if item in LOCATIONS:
            scripts.append(f'    register("{item.key}", {item.first_turn}, {item.roll}, conditions.{item.requirement})')

    # Native Vampiric corruption and spread have priorities 104 and 105.
    for priority, (key, (race, adjective)) in enumerate(CRYPT_RELATIONS.items(), 106):
        effect = EFFECTS[key][0]
        tables["effects"].append((effect, "diplomacy.png", priority, "diplomacy.png", "campaign", True))
        tables["effect_bonus_value_subculture_junctions"].append(("diplomatic_mod", effect, race))
        loc["effects_description_" + effect] = f"Diplomatic relations: %+n with all {adjective} factions"
    from cairn import add_cairn
    add_cairn(tables, loc)
    from wreck import port_income
    port_income(tables, loc, folder)
    bindings = add_tooltips(LOCATIONS + OUTCOMES, tables, loc)
    scripts.append("    tooltip_keys = {" + bindings + "}")
    # The target faction's banner and name appear above the report.
    loc["ulu_feather_killed"] = "The Onyx Crowmen have killed %s (%s) in %s."
    loc["ulu_feather_wounded"] = "The Onyx Crowmen have wounded %s (%s) in %s for 5 turns."

    for what, (scope, name) in BUNDLES.items():
        key = "ulu_" + what
        tables["effect_bundles"].append((key, "", name, scope, 1, "books_of_nagash.png", False, False, True))
        loc["effect_bundles_localised_title_" + key] = name
        loc["effect_bundles_localised_description_" + key] = name
    for what, phrase in [("wagons", "Wagons filled"), ("flasks", "Blood flasks filled"), ("chance", "Chance to finish the contraption")]:
        key = "ulu_progress_" + what
        tables["effects"].append((key, "growth.png", 1, "growth.png", "campaign", True))
        loc["effects_description_" + key] = phrase + (r" %n% per turn" if what == "chance" else r" %n of 3")

    incidents = {f"intro_{x.key}": (x.key, x.name, discovery(x)) for x in LOCATIONS}
    # Preserve the original incident junction IDs, including the first ten endings.
    first = {x.key for x in LOCATIONS[:10]}
    second = {x.key for x in LOCATIONS[10:20]}
    third = {x.key for x in LOCATIONS[20:30]}
    fourth = {x.key for x in LOCATIONS[30:40]}
    entries = list((incidents | INCIDENTS).items())
    fifth = {x.key for x in LOCATIONS[40:47]}
    sixth = {x.key for x in LOCATIONS[47:60]}
    # Append the second report without renumbering released incident options.
    batches = (first, second, third, fourth, fifth, sixth, BY_KEY)
    entries.sort(key=lambda pair: (5 if pair[0] in ("bell_assault", "cracked", "scattered_rats")
                                   else 4 if pair[0] in ("loose_two", "loose_three")
                                   else 3 if pair[0] == "intro_wreck"
                                   else 2 if pair[0] in DANCE_PICTURES and pair[0] != "farewell"
                                   else int(pair[0] == "feather_wounded"),
                                   next(i for i, group in enumerate(batches) if pair[1][0] in group)))
    pictures = {site.key: site.icon for site in LOCATIONS + OUTCOMES}
    for n, (event, (slug, title, story)) in enumerate(entries):
        key = "ulu_" + event
        picture = pictures[DANCE_PICTURES.get(event, slug)]
        tables["incidents"].append((False, key, "all/" + picture, True, "Event", None, False, None, 1.0, False))
        for i, (option, value) in enumerate([("GEN_TARGET_MODEL", None), ("VAR_CHANCE", "100")]):
            tables["cdir_events_incident_option_junctions"].append((63733000 + 2*n + i, key, option, value, "default"))
        loc["incidents_localised_title_" + key] = title
        loc["incidents_localised_description_" + key] = story
    payload_id = 63735000
    for n, (event, (slug, title, story, *choices)) in enumerate(DILEMMAS.items()):
        key = "ulu_" + event
        tables["dilemmas"].append((False, key, story, title, "all/" + BY_KEY[slug].icon, True,
                                   "Event", "UI_CAM_EVENT_Dilemma", None, None, False))
        loc["dilemmas_localised_title_" + key] = title
        loc["dilemmas_localised_description_" + key] = story
        tables["cdir_events_dilemma_option_junctions"].extend([
            (key, 63734000 + n*2, "GEN_TARGET_NONE", None, "target_region_1"),
            (key, 63734001 + n*2, "VAR_CHANCE", "100", "default"),
        ])
        for i, (label, (name, outcome)) in enumerate(zip(("FIRST", "SECOND", "THIRD", "FOURTH")[:len(choices)], choices, strict=True)):
            lookup = key + label
            tables["cdir_events_dilemma_choice_details"].append((label, key, None, None))
            for kind, text in [("label", name), ("title", outcome)]:
                loc["cdir_events_dilemma_choice_details_localised_choice_" + kind + "_" + lookup] = text
            tables["campaign_payload_ui_details"].append((lookup, "UI/skins/default/icon_alert_message.png", "positive", 1))
            loc["campaign_payload_ui_details_description_" + lookup] = outcome
            tables["cdir_events_dilemma_payloads"].append(
                (label, key, payload_id, "TEXT_DISPLAY", f"LOOKUP[{lookup}]", "default"))
            payload_id += 1
    return tables, loc, "\n".join(scripts)


def wide(value):
    raw = value.encode("utf-16-le")
    return pack("<H", len(raw)//2) + raw


def field(kind, value):
    if kind == "o":
        return b"\0" if value is None else b"\1" + field("s", value)
    if kind == "s":
        raw = value.encode()
        return pack("<H", len(raw)) + raw
    return pack("<" + kind, value)


def encode_table(name, entries):
    version, layout = SCHEMA[name]
    guid = str(uuid5(NAMESPACE_URL, "uncapped_unusual_locations/" + name))
    data = b"\xfd\xfe\xfc\xff" + wide(guid)
    if version:
        data += b"\xfc\xfd\xfe\xff" + pack("<I", version)
    data += pack("<BI", 1, len(entries))
    return data + b"".join(field(kind, value) for row in entries
                            for kind, value in zip(layout, row, strict=True))


def encode_text(texts):
    return b"\xff\xfeLOC\0" + pack("<II", 1, len(texts)) + b"".join(
        wide(k) + wide(v) + b"\0" for k, v in sorted(texts.items()))


def build(folder=DEFAULT_DATA):
    tables, texts, calls = rows(folder)
    files = {f"db/{name}_tables/uncapped_unusual_locations": encode_table(name, data)
             for name, data in tables.items()}
    files["text/db/uncapped_unusual_locations.loc"] = encode_text(texts)
    from sixth_records import files as defender_files
    files.update(defender_files())
    from seventh_records import files as seventh_files
    files.update(seventh_files(folder))
    files.update(exchange.images())
    files[ledger.ICON] = (ledger.ART / ledger.ICON).read_bytes()
    base = (ROOT / "src" / SCRIPT).read_text(encoding="utf-8")
    for item in LOCATIONS:
        for subdir in ("buildings/icons", "eventpics/all"):
            path = f"ui/{subdir}/{item.icon}.png"
            files[path] = (ROOT / item.art_folder / path).read_bytes()
    config = (f"local attrition, alignment, damage = {ATTRITION}, {ALIGNMENT}, {DAMAGE}\n"
              f"local raid_price, pairs_of_units, recent = {INVESTIGATION_COST}, {PAIRS}, {RECENT}\n")
    config += (f"local idle_limit, endowment, tithe = {WORKSHOP_IDLE}, {ENDOWMENT}, {TITHE}\n"
               f'local dance = {{regiment="{MASQUE}", preparation={PREPARATION}}}\n'
               f"local challenge_wait = {CHALLENGE_WAIT}\n"
               f"local field_chance, town_chance = {TRAINING[0]}, {TRAINING[1]}\n"
               f'local prize_unit, legacy_prize = "{LOCKSMITH}", "{ABOMINATION}"\n')
    extra = config + "\n".join((HERE / name).read_text(encoding="utf-8")
                               for name in ("sites.lua", "coasts.lua", "batch2.lua", "training.lua", "third_sites.lua", "fourth_sites.lua", "fifth_sites.lua", "tooltips.lua", "expansion.lua", "armies.lua", "choices.lua", "cairn.lua", "brood.lua", "batch3.lua", "muster.lua", "batch4.lua", "bell.lua", "batch5.lua", "batch6.lua", "batch7.lua", "goat.lua", "glass.lua", "wardancers.lua", "wreck.lua", "turns.lua", "campaign.lua"))
    assert extra.count("    -- CATALOGUE") == 1
    files[SCRIPT] = (base + "\n" + extra.replace("    -- CATALOGUE", calls)).encode()
    return encode_pack(files)


def encode_pack(files):
    """Use the same deterministic file order for release builds and art comparisons."""
    index, payload = bytearray(), bytearray()
    for name, content in sorted(files.items()):
        index.extend(pack("<IB", len(content), 0) + name.replace("/", "\\").encode("ascii") + b"\0")
        payload.extend(content)
    return pack("<4s6I", b"PFH5", 3, 0, 0, len(files), len(index), 0) + index + payload


if __name__ == "__main__":
    OUTPUT.parent.mkdir(exist_ok=True, parents=True)
    OUTPUT.write_bytes(build(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DATA))
    print(f"{OUTPUT} ({len(LOCATIONS)} additions, {OUTPUT.stat().st_size:,} bytes)")
