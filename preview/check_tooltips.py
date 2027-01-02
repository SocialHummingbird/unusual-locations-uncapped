"""Check what the building shows and compare gameplay with the released packs."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
import re

from check_art import REDRAW_PACK
from locations import ALIGNMENT, ATTRITION, EFFECTS, LOCATIONS, OUTCOMES, TRAINING
from records import read_table
from tooltips import EXPENSIVE, SCOPE
from events import BUNDLES, DILEMMAS, add_bundles
from exchange import STANDARDS
import check_native as native
import ledger


# Earlier releases used the native chance notice even for guaranteed events.
EVENT = "wh3_main_minor_cults_chance_of_event_dummy"
# The native effect is signed. Its amount is added to each corruption type.
REDUCTION = "wh3_main_effect_corruption_reduction_buildings"
CORRECTIONS = {"ulu_pilgrims_1": 2, "ulu_chapel_1": 2, "ulu_charter_lzd_1": 8}
VAMPIRIC = "wh3_main_effect_corruption_vampiric_buildings"
CRYPT_TARGETS = {
    "wh_main_faction_political_diplomacy_mod_empire": ("ulu_crypt_empire", "wh_main_sc_emp_empire"),
    "wh_dlc05_faction_political_diplomacy_mod_bretonnia": ("ulu_crypt_bretonnia", "wh_main_sc_brt_bretonnia"),
    "wh3_main_faction_political_diplomacy_mod_kislev": ("ulu_crypt_kislev", "wh3_main_sc_ksl_kislev"),
}


def add_sotek_review(old, additions):
    """The fourth Pit uses the same building and settlement settings as stage three."""
    def fourth(value):
        if isinstance(value, str):
            return value.replace("ulu_sotek3", "ulu_sotek4").replace("63732215", "63732315")
        return 63732315 if value == 63732215 else value

    for name in ("building_superchains", "building_chains", "building_chain_availability_sets",
                 "building_chain_set_items", "building_set_to_building_junctions", "building_levels",
                 "building_culture_variants", "settlement_type_to_building_chains_junctions",
                 "armed_citizenry_unit_groups", "building_level_armed_citizenry_junctions",
                 "slot_sets", "slot_set_items"):
        rows = read_table(old[f"db/{name}_tables/uncapped_unusual_locations"], name)
        extra = [tuple(map(fourth, row)) for row in rows if any(fourth(v) != v for v in row)]
        assert extra, name
        additions.setdefault(name, []).extend(extra)
    additions["armed_citizenry_units_to_unit_groups_junctions"].extend(
        (637323150 + i, 2000, unit, "ulu_sotek4_1") for i, unit in enumerate(
            ["wh2_dlc12_lzd_inf_skink_red_crested_0"] * 3 + ["wh2_main_lzd_cha_skink_chief_0"]))
    additions["units_to_groupings_military_permissions"].append(
        ("wh2_main_lzd_cha_skink_chief_0", "wh3_main_rogue_minor_cults"))
    additions["effects"].append(
        ("ulu_tip_sotek_adjacent", "corruption_skaven.png", 3, "corruption_skaven.png", "campaign", True))
    additions["building_effects_junction"].extend([
        ("ulu_sotek3_1", "ulu_tip_sotek_adjacent", SCOPE, 1, 1, 0, ""),
        ("ulu_sotek4_1", "ulu_tip_sacrifice", SCOPE, 1, 1, 0, ""),
        ("ulu_sotek4_1", "ulu_tip_sotek_adjacent", SCOPE, 1, 1, 0, "")])


def check_local_reviews(root, files, scripts, script, read_text):
    """Limit the edits since r2.10 to the eight reviewed locations, 12–19."""
    pack = root / "dist-preview/r2.10/uncapped_unusual_locations.pack"
    assert sha256(pack.read_bytes()).hexdigest() == "02d516ddc193b70078864706375a108d57788236089e167a0067a50676362881"
    old = dict(scripts(pack, 3, re.compile(".*")))
    loc = "text/db/uncapped_unusual_locations.loc"
    subcultures = "effect_bonus_value_subculture_junctions"
    assert old.keys() | {f"db/{subcultures}_tables/uncapped_unusual_locations"} == files.keys()
    level = "ulu_roost_1"
    unit = "wh3_dlc24_cth_inf_onyx_crowmen"
    ranks = {"ulu_tip_crowmen": 2, "ulu_tip_spies": 6, "ulu_tip_scattered": 105, "ulu_tip_crow": 106}
    additions = {
        # The Workshop's two eye details now follow the new effect order.
        "effects_additional_tooltip_details": [],
        "dilemmas": [],
        "effect_bundles": [("ulu_temple_road", "", "The Temple Road", "force", 1, "books_of_nagash.png", False, False, True)],
        subcultures: [("diplomatic_mod", key, race) for key, race in CRYPT_TARGETS.values()],
        "effects": [
            ("ulu_tip_no_corpses", "corruption_vampiric.png", 3, "corruption_vampiric.png", "campaign", True),
            *((key, "diplomacy.png", i, "diplomacy.png", "campaign", True)
              for i, (key, _) in enumerate(CRYPT_TARGETS.values(), 106))],
        "building_effects_junction": [("ulu_garden_1", "ulu_tip_no_corpses", SCOPE, 1, 1, 0, "")],
        "armed_citizenry_unit_groups": [(level,)],
        "armed_citizenry_units_to_unit_groups_junctions": [(637320130+i, 2000, unit, level) for i in range(2)],
        "building_level_armed_citizenry_junctions": [(level, 63732013, level)],
        "incidents": [(False, "ulu_feather_wounded", "all/ulu_moon_roost", True, "Event", None, False, None, 1, False)],
        "cdir_events_incident_option_junctions": [
            (63733242, "ulu_feather_wounded", "GEN_TARGET_MODEL", None, "default"),
            (63733243, "ulu_feather_wounded", "VAR_CHANCE", "100", "default")],
        # Crowmen already have permission from the mirror garrison.
        "units_to_groupings_military_permissions": [],
    }
    add_sotek_review(old, additions)
    changed_tables = set(additions)
    assert {p for p in files if old.get(p) != files[p]} == {loc, script} | {
        f"db/{name}_tables/uncapped_unusual_locations" for name in changed_tables}
    for name in changed_tables:
        path = f"db/{name}_tables/uncapped_unusual_locations"
        rows = read_table(old[path], name) if path in old else []
        if name == "building_levels":
            rows = [(*row[:4], 4 * 5000, *row[5:]) if row[0] == "ulu_dragon_1" else row for row in rows]
        elif name == "dilemmas":
            rows = [(row[0], row[1], DILEMMAS[row[1][4:]][2], *row[3:])
                    if row[1] in ("ulu_dragon", "ulu_dragon_no1") else row for row in rows]
        if name == "effects":
            priorities = {**ranks, "ulu_tip_cohorts_sotek3": 4,
                          "ulu_tip_munitions": 2, "ulu_tip_decision_workshop": 4,
                          "ulu_tip_raided": 4, "ulu_tip_training": 5}
            rows = [(k, icon, priorities.get(k, rank), *rest) for k, icon, rank, *rest in rows]
        elif name == "building_effects_junction":
            original = (level, *EFFECTS["cathay"], 5, 5, 0, "")
            rows[rows.index(original)] = (level, *EFFECTS["cathay"], 10, 10, 0, "")
            # Only swap the presentation records. Keep each original value, scope and condition.
            swaps = {("ulu_garden_1", VAMPIRIC): VAMPIRIC + "_bad",
                     ("ulu_crypt_1", VAMPIRIC + "_bad"): VAMPIRIC}
            swaps.update({("ulu_crypt_1", old_key): key for old_key, (key, _) in CRYPT_TARGETS.items()})
            rows = [(site, swaps.get((site, key), key), *rest) for site, key, *rest in rows]
        assert Counter(read_table(files[path], name)) == Counter(rows + additions.get(name, [])), name
    def outside_reviews(lua):
        # Compare the rest of the campaign, including the shared discovery
        # and owner-turn guards. The Pit's battle eligibility code must stay identical.
        body = re.sub(rb"(?m)^[ \t]*--[^\n]*\n", b"", gameplay(lua))
        body = re.sub(rb"local function sacrifice\(s, region\).*?local function reveal\(",
                      b"local function reveal(", body, count=1, flags=re.S)
        body = body.replace(b"sotek4=true,", b"").replace(b'slots.sotek4 = "wh3_main_slot_set_minor_cult_63732315"', b"")
        body = re.sub(rb"(?:function batch\.crow_chance|local function crowmen)\(.*?local function safe_house",
                      b"local function safe_house", body, count=1, flags=re.S)
        body = body.replace(b'for key, report in pairs(state().feathers or {}) do common.set_context_value(key, report) end', b"")
        body = body.replace(b"roost=true,", b"", 1).replace(b"crowmen(s, r)", b"crowmen(r)")
        body = body.replace(b'if kind == "muster" or kind == "roost" then', b'if kind == "muster" then')
        body = body.replace(b'if s.kind == "roost" then s.crowmen = true end', b"")
        body = body.replace(b'if s.kind == "roost" and not s.crowmen then s.crowmen = transform(s, "roost") end', b"")
        body = re.sub(rb'local road_effect = .*?local function movement\(', b'local function movement(', body, count=1, flags=re.S)
        body = body.replace(b'if s.kind == "manann" then batch.upgrade_temple(s) end', b"")
        body = body.replace(b'toggle(c, "temple_road")', b'toggle(c, "passage")')
        body = body.replace(b'local key = temple and "temple_road" or "toll"', b"")
        body = body.replace(b'local effects = temple and road_effect or {{"wh_main_effect_force_all_campaign_movement_range", -50}}', b"")
        body = body.replace(b'toggle(c, key, here and effects)',
                            b'toggle(c, temple and "passage" or "toll", here and { '
                            b'{"wh_main_effect_force_all_campaign_movement_range", temple and 30 or -50}})')
        # Only the temple's sea lookup changed. Keep the Beacon and the coverage map in the comparison.
        body = re.sub(rb'function batch\.sheltered\(lord\).*?local coast = waters',
                      b'function batch.sheltered(lord) local coast = waters', body, count=1, flags=re.S)
        body = body.replace(b"local challenge_wait = 3\n", b"")
        body = re.sub(rb"function batch\.challenge_left\(s\).*?function batch\.arrival\(",
                      b"function batch.arrival(", body, count=1, flags=re.S)
        body = body.replace(b"batch.challenge_left(s) == 0 and c:faction()", b"s.started < cm:turn_number() and c:faction()")
        body = body.replace(b"batch.challenge_left(s) == 0 and present(r)", b"present(r)")
        return body.split()
    assert b"local idle_limit, endowment, tithe = 5, 3000, 2500" in files[script]
    expected_script = old[script].replace(b"idle_limit, endowment, tithe = 5, 1000,", b"idle_limit, endowment, tithe = 5, 3000,")
    assert outside_reviews(expected_script) == outside_reviews(files[script])
    before, after = read_text(old[loc]), read_text(files[loc])
    garden_labels = {"effects_description_" + key for key, _ in CRYPT_TARGETS.values()}
    garden_labels.add("effects_description_ulu_tip_no_corpses")
    pit_labels = {k.replace("ulu_sotek3", "ulu_sotek4") for k in before if k.startswith("building_") and "ulu_sotek3" in k}
    pit_labels.add("effects_description_ulu_tip_sotek_adjacent")
    temple_labels = {"effect_bundles_localised_" + field + "_ulu_temple_road" for field in ("title", "description")}
    assert after.keys() == before.keys() | garden_labels | pit_labels | temple_labels | {"ulu_feather_killed", "ulu_feather_wounded",
        "incidents_localised_title_ulu_feather_wounded", "incidents_localised_description_ulu_feather_wounded"}
    for key in ("ulu_feather", "ulu_feather_wounded"):
        assert after["incidents_localised_title_" + key] == "A Feather on the Pillow"
        assert key + "_%d" in after["incidents_localised_description_" + key]
    changed = {k for k in before if before[k] != after[k]}
    assert "All armies in this province" in after["campaign_payload_ui_details_description_ulu_capsFIRST"]
    assert "Spellcasters you recruit in this province" in after["campaign_payload_ui_details_description_ulu_capsFIRST"]
    assert "Five Squig Herds replace the Fanatics" in after["campaign_payload_ui_details_description_ulu_capsSECOND"]
    expected = {"incidents_localised_description_ulu_intro_caps"}
    expected.update("effects_description_ulu_tip_" + key for key in
                    ("decision_caps", "miscast_caps", "miscast_growers", "taste"))
    for choice in ("FIRST", "SECOND"):
        payload = "campaign_payload_ui_details_description_ulu_caps" + choice
        title = "cdir_events_dilemma_choice_details_localised_choice_title_ulu_caps" + choice
        expected.update((payload, title))
        assert after[payload] == after[title]
    notices = {"effects_description_" + key for key in ranks}
    notices.update({"effects_additional_tooltip_details_localised_description_ulu_tip_crow",
                    "incidents_localised_description_ulu_intro_roost"})
    expected.update(notices)
    expected.add("incidents_localised_description_ulu_feather")
    expected.update({"incidents_localised_description_ulu_intro_garden", "effects_description_ulu_tip_morr",
                     "effects_description_ulu_tip_bodies", "effects_additional_tooltip_details_localised_description_ulu_tip_morr"})
    expected.update({"incidents_localised_title_ulu_intro_sotek", "incidents_localised_description_ulu_intro_sotek",
                     "effects_description_ulu_tip_sacrifice", "effects_additional_tooltip_details_localised_description_ulu_tip_sacrifice"})
    for suffix in ("", "2", "3"):
        expected.update({"building_chains_encyclopedia_name_ulu_sotek" + suffix,
                         "building_culture_variants_name_ulu_sotek" + suffix + "_1wh2_main_rogue",
                         "effects_description_ulu_tip_cohorts_sotek" + suffix})
    expected.update({"building_chains_chain_tooltip_ulu_workshop", "building_chains_chain_tooltip_ulu_guild",
                     "cdir_events_dilemma_choice_details_localised_choice_label_ulu_workshopFIRST"})
    for key in ("range", "decision_workshop"):
        expected.update({"effects_description_ulu_tip_" + key,
                         "effects_additional_tooltip_details_localised_description_ulu_tip_" + key})
    expected.update("effects_description_ulu_tip_" + key for key in ("expose", "kislev", "raided", "training"))
    expected.update({"incidents_localised_description_ulu_intro_akshina",
                     "effects_additional_tooltip_details_localised_description_ulu_tip_training"})
    expected.update({"incidents_localised_description_ulu_intro_manann",
                     "effects_additional_tooltip_details_localised_description_ulu_tip_shelter"})
    expected.update("effects_description_ulu_tip_" + key for key in ("tides", "shelter", "port"))
    expected.update({"building_chains_encyclopedia_description_ulu_dragon",
                     "building_short_description_texts_short_description_ulu_dragon_1",
                     "incidents_localised_description_ulu_intro_dragon",
                     "effects_description_ulu_tip_tithe", "effects_description_ulu_tip_challenge"})
    for kind in ("dragon", "dragon_no1"):
        expected.update({"dilemmas_localised_description_ulu_" + kind,
                         "campaign_payload_ui_details_description_ulu_" + kind + "FIRST",
                         "cdir_events_dilemma_choice_details_localised_choice_title_ulu_" + kind + "FIRST"})
    assert expected == changed, expected ^ changed
    assert after["incidents_localised_description_ulu_intro_roost"] == (
        "At sundown the watch counted the gargoyles on the governor’s roof.\n\nOne of the gargoyles counted the watch.")
    assert "including yours" in after["effects_description_ulu_tip_spies"]
    assert "−40%% in this region" in after["effects_description_ulu_tip_crowmen"]
    assert "sacked" in after["effects_description_ulu_tip_scattered"]
    eye = after["effects_additional_tooltip_details_localised_description_ulu_tip_crow"]
    assert "+1% chance for each additional enemy Hero in your territory, up to 10%" in eye
    for key in notices:
        assert not re.search(r"assassin|pillow|feather|kill|immortal|slain|wound.{0,8} (?:for|5|five)", after[key], re.I)
    print("PASS  Locations 12–19 against r2.10, retained all other sites, illustrations and discovery rules")
    return old


def check_crown_review(root, files, scripts, read_text):
    """Compare the local edit to r2.9 before replaying the older art checks."""
    pack = root / REDRAW_PACK
    record = json.loads((root / "preview/evidence/full-art/evidence.json").read_text())
    assert sha256(pack.read_bytes()).hexdigest() == record["preview_sha256"]
    old = dict(scripts(pack, 3, re.compile(".*")))
    loc = "text/db/uncapped_unusual_locations.loc"
    effects = "db/effects_tables/uncapped_unusual_locations"
    junctions = "db/building_effects_junction_tables/uncapped_unusual_locations"
    from check_locksmith import compare_pits
    compare_pits(files, old, read_text)
    # The native warning has priority 2. It now precedes both green rows.
    tips = ("crown_ambush", "crown_stealth", "rising", "investigate")
    ranks = {"ulu_tip_" + k: i for i, k in enumerate(tips, 3)}
    assert [r for r in read_table(files[effects], "effects") if r[0] not in ("ulu_grafts", "ulu_lock_rank", "ulu_tip_locksmith")] == [
        (key, icon, ranks.get(key, rank), *rest)
        for key, icon, rank, *rest in read_table(old[effects], "effects") if key not in ("ulu_tip_thing", "ulu_thing")]
    def other_sites(data):
        return Counter(r for r in read_table(data[junctions], "building_effects_junction") if r[0] != "ulu_pits_1")
    assert other_sites(files) == other_sites(old)
    before, after = read_text(old[loc]), read_text(files[loc])
    changed = {k for k in before.keys() & after.keys() if before[k] != after[k]}
    expected = {"incidents_localised_description_ulu_intro_pits", "effects_description_ulu_tip_rampage",
                "building_short_description_texts_short_description_ulu_crown_1",
                "building_chains_encyclopedia_description_ulu_crown",
                "incidents_localised_description_ulu_intro_crown"}
    expected.update("effects_description_ulu_tip_" + k for k in tips)
    for key in ("ulu_investigateSECOND", "ulu_investigate_no0SECOND"):
        for prefix in ("campaign_payload_ui_details_description_",
                       "cdir_events_dilemma_choice_details_localised_choice_title_"):
            expected.add(prefix + key)
            assert after[prefix + key] == ("Move the camp to another eligible settlement you own. "
                                           "Its chance of an event stays the same.")
    assert changed == expected, changed ^ expected
    print("PASS  r2.9 comparison, Red Crown wording and display order, Pits and The Locksmith.")
    return old


def check_location_review(root, files, scripts, read_text):
    """Keep each location's editorial changes separate from gameplay and the other sites."""
    release = root / "dist-preview/r2.8/uncapped_unusual_locations.pack"
    pilot = json.loads((root / "art/pilot/exports.json").read_text())
    assert sha256(release.read_bytes()).hexdigest() == pilot["pack_sha256"]
    baseline = dict(scripts(release, 3, re.compile(".*")))
    loc = "text/db/uncapped_unusual_locations.loc"
    changes = {"ancillaries", "ancillary_info", "ancillary_types", "effect_bundles", "ancillary_to_effects",
               "armed_citizenry_units_to_unit_groups_junctions", "units_to_groupings_military_permissions",
               "effect_bundles_to_effects_junctions", "building_effects_junction", "effects", "effects_additional_tooltip_details",
               "campaign_payload_ui_details", "cdir_events_dilemma_choice_details",
               "cdir_events_dilemma_option_junctions", "cdir_events_dilemma_payloads", "dilemmas"}
    def table(name):
        return f"db/{name}_tables/uncapped_unusual_locations"
    from keepers import files as equipment
    from locations import KEEPERS, LAPS, WYVERN
    changes.update(native.CHANGED)
    assert {k for k in baseline if k not in files} == set(map(table, native.RETIRED))
    added = {path for path, data in equipment()} | {f"ui/units/icons/{KEEPERS}.png"}
    assert files.keys() == baseline.keys() - set(map(table, native.RETIRED)) | added | set(map(table, native.NEW_TABLES)) | {x.icon for x in STANDARDS} | {ledger.ICON,
        table("ancillary_to_included_agents"), table("banners"), table("banners_permitted_unit_sets")}
    art = {f"ui/{folder}/{site.icon}.png" for site in LOCATIONS if site.key in native.SITES
           for folder in ("buildings/icons", "eventpics/all")}
    art.update(f"ui/units/icons/{key}.png" for key in (WYVERN, LAPS))
    assert len(art) == 26
    assert {k for k in baseline.keys() & files.keys() if baseline[k] != files[k]} == art | {
        loc, "ui/eventpics/all/ulu_last_loaf.png", "ui/buildings/icons/ulu_last_loaf.png",
        "ui/eventpics/all/ulu_carrion_exchange.png", "ui/buildings/icons/ulu_carrion_exchange.png",
        "ui/eventpics/all/ulu_crooked_observatory.png", "ui/buildings/icons/ulu_crooked_observatory.png",
        "ui/eventpics/all/ulu_second_muster.png", "ui/buildings/icons/ulu_second_muster.png",
        "ui/eventpics/all/ulu_shrine_of_stromfels.png", "ui/buildings/icons/ulu_shrine_of_stromfels.png",
        "ui/eventpics/all/ulu_gnoblar_scrapheap.png", "ui/buildings/icons/ulu_gnoblar_scrapheap.png",
        "script/campaign/mod/uncapped_unusual_locations.lua", *map(table, changes),
    }
    # Preserve all other records, including the payload IDs of later sites.
    def related(row):
        if row == ("wh_main_vmp_cha_wight_king_0", "wh3_main_rogue_minor_cults"):
            return True
        if any(isinstance(x, str) and x.startswith(("ulu_muster", "ulu_company_", ledger.KEY, "ulu_arrears",
                                                   "ulu_tip_company_winds")) for x in row):
            return True
        return any(isinstance(x, str) and x.startswith(("ulu_exchange_", "ulu_tip_exchange_", "ulu_tip_wagons", "ulu_tip_decision_exchange",
                   "ulu_last_stand", "ulu_butchers_colours", "ulu_marksman")) for x in row)
    for name in changes:
        def unchanged(pack):
            return Counter(r for r in read_table(pack[table(name)], name)
                           if not related(r) and not native.touched_row(name, r))
        before, after = unchanged(baseline), unchanged(files)
        # The Scrapheap loses its early outcome row and gains an eye on the battle rule.
        if name in ("effects", "building_effects_junction"):
            idx = 0 if name == "effects" else 1
            removed, = (row for row in before if row[idx] == "ulu_tip_finished")
            assert name == "effects" or removed[0] == "ulu_scrap_1"
            before[removed] -= 1
        if name == "effects_additional_tooltip_details":
            added, = (row for row in after if row[0] == "ulu_tip_scrap_battle")
            after[added] -= 1
        assert before == after, (name, list(before - after)[:2], list(after - before)[:2])
    old, new = read_text(baseline[loc]), read_text(files[loc])
    assert old.keys() - new.keys() == native.REMOVED | {"effects_description_ulu_tip_finished"}
    def revised_text(k):
        if native.touched_text(k):
            return True
        if any(key in k for key in ("ulu_muster", "ulu_intro_muster", "ulu_tip_decision_muster", ledger.KEY,
                                     "ulu_company", "ulu_arrears", "ulu_tip_company_winds")):
            return True
        return "ulu_exchange" in k or "ulu_intro_exchange" in k or "ulu_tip_exchange_" in k or k in {
            "effects_description_ulu_tip_wagons", "effects_description_ulu_tip_decision_exchange"
        } or any("ulu_" + item.key in k for item in STANDARDS)
    assert {k for k in new.keys() - old.keys() if not revised_text(k)} == {
        "effects_additional_tooltip_details_localised_description_ulu_tip_scrap_battle"}
    changed = {k for k in old.keys() & new.keys() if old[k] != new[k] and not revised_text(k)}
    assert new["building_short_description_texts_short_description_ulu_muster_1"] == old["building_short_description_texts_short_description_ulu_muster_1"]
    assert new["building_chains_chain_tooltip_ulu_company"] == "Undead Mercenaries"
    assert "headstones" in new["incidents_localised_description_ulu_intro_muster"]
    assert "2,000 gold" in new["effects_description_ulu_tip_decision_muster"]
    assert "third" in new["cdir_events_dilemma_choice_details_localised_choice_label_ulu_muster_lastFIRST"]
    flavour = "building_short_description_texts_short_description_ulu_beacon_1"
    encyclopedia = "building_chains_encyclopedia_description_ulu_beacon"
    discovery = "incidents_localised_description_ulu_intro_beacon"
    effect = "effects_description_ulu_tip_wrecks"
    detail = "effects_additional_tooltip_details_localised_description_ulu_tip_wrecks"
    loaf = "incidents_localised_description_ulu_intro_loaf"
    offer = "effects_description_ulu_tip_decision_loaf"
    later = "effects_description_ulu_tip_follow_up"
    observatory = "incidents_localised_description_ulu_intro_observatory"
    alignment_detail = "effects_additional_tooltip_details_localised_description_ulu_tip_alignment"
    expected = {flavour, encyclopedia, discovery, effect, detail, loaf, offer, later,
                observatory, alignment_detail, "effects_description_ulu_tip_alignment", "effects_description_ulu_tip_winds"}
    expected.update({"incidents_localised_description_ulu_intro_stromfels",
                     "incidents_localised_description_ulu_stromfels", "effects_description_ulu_tip_blessing",
                     "effects_description_ulu_tip_departure", "effects_additional_tooltip_details_localised_description_ulu_tip_blessing"})
    expected.update({"incidents_localised_description_ulu_intro_scrap", "incidents_localised_description_ulu_launcher",
                     "effects_description_ulu_tip_scrap", "effects_description_ulu_tip_scrap_battle",
                     "effects_description_ulu_progress_chance"})
    for phase in ("loaf", "free"):
        short = f"building_short_description_texts_short_description_ulu_{phase}_1"
        chain = f"building_chains_encyclopedia_description_ulu_{phase}"
        expected.update((short, chain))
        assert new[short] == new[chain] and new[short] not in new[loaf]
    assert changed == expected, sorted(changed ^ expected)
    assert len(new[loaf].split("\n\n")) == 2 and "watch" in new[loaf] and "first bill" in new[loaf]
    assert "10–20 turns after the offer is accepted" in new[later]
    assert new[flavour] == new[encyclopedia] and new[flavour] not in new[discovery]
    assert len(new[discovery].split("\n\n")) == 3 and "%" not in new[discovery]
    assert f"{ATTRITION}%% attrition per turn" in new[effect]
    assert "all armies in the neighbouring sea region (excluding armies in port)" in new[effect]
    assert "faction’s turn" in new[detail] and "Temple of Manann" in new[detail]
    assert len(new[observatory].split("\n\n")) == 2 and new[observatory].endswith("the discovery appears to be mutual.")
    assert "%" not in new[observatory] and new["building_short_description_texts_short_description_ulu_observatory_1"] not in new[observatory]
    assert all(term in new[alignment_detail] for term in ("single roll", "0 Tzeentch corruption", "Warriors of Chaos",
               "Norsca", "Beastmen", "Daemons of Chaos", "Tzeentch and Chaos Dwarfs"))
    print("PASS  r2.8 differences confined to the reviewed sites, twelve training sites and Keepers.")
    return baseline


def check_main_notices(effects, texts, tables, script):
    """A discovery message, dilemma or eye detail cannot satisfy a building check."""
    def main(place, key, *terms, condition=""):
        assert effects(place).get(key) == condition, (place, key)
        row = texts["effects_description_ulu_tip_" + key].replace("%%", "%")
        assert all(word.lower() in row.lower() for word in terms), (place, key, terms, row)
        return row

    # Explain traits on buildings that already grant them. Keep the Caverns'
    # recruitment reward off the starting building until the player decides.
    automatic = {
        "ulu_mad_cap_taste": ("growers", "taste", "spellcasters", "province", "miscast"),
        "ulu_pyre": ("field", "pyre", "Lord", "destroy"),
        "ulu_tunnel": ("burrow", "tunnel", "Lord", "destroy"),
    }
    choices = {
        "ulu_beyond": ("door", "decision_door", "Hero"),
        "ulu_nearly": ("riddle", "decision_riddle", "Hero"),
        "ulu_toast": ("cask", "decision_cask", "Lord"),
        "ulu_convoy": ("market", "convoy", "Lord"),
        "ulu_inquisitor": ("residence", "decision_residence", "Hero"),
        "ulu_shattered": ("warshrine", "voice", "Lord"),
        "ulu_answered": ("warshrine", "voice", "Lord"),
    }
    seven = {"ulu_operation_"+str(i) for i in range(1,11)} | {"ulu_commission","ulu_outside","ulu_seniority"}
    main("pocket","clock_collapse","spellcaster","Outside of Time","wounded")
    main("sawbones","operation","50%","ten","permanent")
    main("footprint","stamp","3%","1%","tier-zero")
    main("chains","break_chains","5%","ten turns","immunity")
    teaching = {"ulu_" + trait for trait in native.LESSONS}
    assert automatic.keys() | choices.keys() | seven | teaching | {"ulu_hunter", "ulu_tamer", "ulu_bird"} == {row[0] for row in tables["character_traits"]}
    main("loft", "pigeon_hero", "Heroes recruited in this province gain a permanent trait.")
    for kind, phase, lord, hero in native.TEACHERS:
        keys = {"coach": "vigil_training", "workshop": "range", "nest": "wyvern_training",
                "ice": "mammoth_training", "range": "gun_damage", "pilgrims": "chapel_training",
                "pit": "pit_training", "refugees": "poison" if phase == "charter_def" else "stalk",
                "derby": "race_training_40" if phase == "circuit" else "race_training_20"}
        key = keys[kind]
        row = main(phase, key, "recruited", "province")
        eye = texts["effects_additional_tooltip_details_localised_description_ulu_tip_" + key]
        for role, lesson in (("Lord", lord), ("Hero", hero)):
            if lesson:
                assert role in row, (phase, role)
                reveal = native.LESSONS[lesson].title in row + eye
                assert reveal == (kind != "workshop"), (phase, lesson)
    for trait, (place, key, *terms) in automatic.items():
        name = texts["character_trait_levels_onscreen_name_" + trait]
        main(place, key, name, "trait", *terms, condition="SkavenCorruption100" if place == "burrow" else "")
    assert "hunt_prize" not in effects("cairn") and "hunt" not in effects("oath")
    main("cairn", "hunt", "Win a battle in this province to trigger an event.")
    for phase in ("cairn", "oath"):
        main(phase, "slayers", "local recruitment of Slayers")
        main(phase, "slayer_rank", "+5 recruit rank")
    for trait, (place, key, who) in choices.items():
        if trait == "ulu_toast":
            row = main(place, key, who, "in this region", "event next turn")
            assert not any(s in row.lower() for s in ("trait", "regeneration", "psychology"))
            assert "Regeneration" in texts["campaign_payload_ui_details_description_ulu_caskFIRST"]
        else:
            row = main(place, key, "trait", "dilemma", who)
        assert texts["character_trait_levels_onscreen_name_" + trait] not in row
    for phase in ("field1", "field2", "field3", "field4"):
        main(phase, "pyre", "Keeper of the Pyre")
    for phase in ("oath", "barrow", "chapter", "rest", "quarter", "consecrated"):
        assert not set(effects(phase)).intersection({"hunt_prize", "pyre", "decision_residence",
                                                    "decision_cask", "convoy", "voice"})
    assert texts["incidents_localised_description_ulu_intro_caps"] == (
        "The Night Goblin selling Mad Caps at the mouth of the cavern swears they’re perfectly safe.\n\n"
        "His assistant has just gone through a wall.")
    assert texts["building_effect_context_expressions_display_text_ulu_surplus_four"] == "When population surplus is 4 or more"
    for place, amount in (("caps", 20), ("growers", 40)):
        main(place, "magic_" + place, f"+{amount}", "all armies in this province")
        main(place, "miscast_" + place, f"+{amount}%", "all spellcasters in armies in this province")
    assert all("decision_caps" not in effects(k) for k in ("growers", "squigs"))
    assert not any("effects_additional_tooltip_details_localised_description_ulu_tip_" + k in texts
                   for k in effects("caps"))
    main("growers", "taste", "you recruit in this province", "permanent", "+10", "+5%")
    print("PASS  Caverns state the threshold, only the retained growers advertise the trait")
    # Vanilla traits have no entry in the mod's character_traits table. Check
    # the campaign script as well so a new one needs a corresponding notice.
    vanilla = set(re.findall(r"\bwh\w+_trait_\w+\b", script.decode()))
    covered = {"wh3_trait_blessing_of_the_lady", "wh2_main_trait_sea_legs", "wh2_main_trait_wins_at_sea",
               "wh3_trait_assassins_training", "wh3_main_trait_corrupted_tzeentch","wh3_main_trait_wounded"}
    assert vanilla == covered, ("Review main building notices for vanilla traits", vanilla ^ covered)
    main("blackgrave","lady_grave","The Blessing of the Lady","trait","75 Control","5%","20%","Bretonnian")
    main("cellars","fuse","Razing","entire","50%","25%")
    main("inn","yarn","−15","+15","each turn")
    main("stromfels", "blessing", "start of your turn", "one of your Lords", "this province", "traits associated with this location")
    main("stromfels", "departure", "This location will then be removed")
    main("akshina", "training", "gain a trait", "start of your turn", *(f"{p}%" for p in TRAINING))
    warning = main("observatory", "alignment", "An Unfortunate Alignment", f"{ALIGNMENT}% chance at the start of your turn",
                   "Tzeentch corruption to surge", "Lords in this region", "negative trait")
    assert warning.count("%") == 1 and "province" not in warning and "50" not in warning
    main("observatory", "winds", "+30 for 5 turns", "your armies starting their turn in this region",
         condition="TzeentchCorruption50")
    # Check every pre-event surface, including the eye and the discovery popup.
    for place in ("stromfels", "observatory"):
        early = [texts["incidents_localised_description_ulu_intro_" + place],
                 texts["building_short_description_texts_short_description_ulu_" + place + "_1"]]
        for key in effects(place):
            early.extend(texts.get(prefix + "ulu_tip_" + key, "") for prefix in (
                "effects_description_", "effects_additional_tooltip_details_localised_description_"))
        for phrase in ("Seafarer", "Master & Commander", "movement range", "leadership", "melee attack",
                       "Corrupted by Tzeentch", "100 Tzeentch", "+100", "for 1 turn"):
            assert phrase.lower() not in "\n".join(early).lower(), (place, phrase)
    assert "due in on Thursday" in texts["incidents_localised_description_ulu_intro_stromfels"]
    blessing = texts["incidents_localised_description_ulu_stromfels"]
    assert all(x in blessing for x in ("{{CcoCampaignEventIncident:FirstTargetName}}", "Seafarer", "Master & Commander", "full rank"))
    eye = "effects_additional_tooltip_details_localised_description_ulu_tip_"
    assert all(x in texts[eye + "blessing"] for x in ("leading an army", "at random", "full rank", "will wait"))
    assert all(x in texts[eye + "alignment"] for x in ("leading armies", "friend or foe", "0 Tzeentch corruption"))
    print("PASS  Stromfels and Observatory keep trait outcomes out of both tooltips and discovery notices")
    intro = texts["incidents_localised_description_ulu_intro_scrap"]
    assert "pacing out the distance" in intro and "broken sword" not in intro
    chance = main("scrap", "scrap", "contraption", "start of your turn")
    battle = main("scrap", "scrap_battle", "Each battle fought in this province", "1 percentage point")
    detail = texts[eye + "scrap_battle"]
    assert "any faction" in detail and "100%" in detail
    progress = texts["effects_description_ulu_progress_chance"]
    assert "%n% per turn" in progress
    assert not re.search(r"Scraplauncher|garrison|Control|first shot", "\n".join(
        [intro, chance, battle, detail, progress, texts["building_short_description_texts_short_description_ulu_scrap_1"]]), re.I)
    assert effects("scrap") == {k: "" for k in ("scrap", "scrap_battle", EFFECTS["price"][0], EFFECTS["rank"][0])}
    assert effects("launcher") == {EFFECTS["control"][0]: ""}
    finish = texts["incidents_localised_description_ulu_launcher"]
    assert all(s in finish for s in ("first shot", "for the second.", "recruit rank return to normal",
                                     "One Gnoblar Scraplauncher", "garrison", "−3 Control"))
    print("PASS  Scrapheap hides the outcome until Mind the Spoon and keeps the battle rule on the building")
    assert effects("crown") == {k: "" for k in (EXPENSIVE, "crown_ambush", "crown_stealth", "rising", "investigate")}
    assert main("crown", "crown_ambush") == "[[col:green]]Ambush success chance +10%[[/col]]"
    assert texts["incidents_localised_description_ulu_intro_crown"] == (
        "The new watch captain has doubled the guard.\n\n"
        "Every man he’s posted to the north gate has come back wearing the same little red crown.")
    for k in ("building_short_description_texts_short_description_ulu_crown_1",
              "building_chains_encyclopedia_description_ulu_crown"):
        assert texts[k] == "The sentries swear the antlers above the gate were smaller yesterday."
    assert not any(eye + k in texts for k in effects("crown"))
    print("PASS  Red Crown discovery and building keep both events secret")
    print("PASS  Main building rows cover all custom traits and the three vanilla trait sources")


def check_garden(tables, texts, vanilla):
    """Both versions benefit their own settlement. Compare the actual bonus targets with WH3."""
    bonuses = "effect_bonus_value_pooled_resource_factor_junctions"
    factors = read_table(vanilla[bonuses], bonuses)
    diplomacy = "effect_bonus_value_subculture_junctions"
    relations = read_table(vanilla[diplomacy], diplomacy)
    by_key = {r[0]: r for r in read_table(vanilla["effects"], "effects") + tables["effects"]}
    for key, positive in ((VAMPIRIC, True), (VAMPIRIC + "_bad", False)):
        assert by_key[key][-1] is positive
        assert [r for r in factors if r[1] == key] == [
            ("base_amount", key, "wh3_main_corruption_vampiric_factor_buildings")]
    for (original, (key, race)), name in zip(CRYPT_TARGETS.items(), ("Empire", "Bretonnian", "Kislev"), strict=True):
        assert [r for r in relations if r[1] == original] == [("diplomatic_mod", original, race)]
        assert ("diplomatic_mod", key, race) in tables[diplomacy] and by_key[key][-1]
        assert texts["effects_description_" + key] == f"Diplomatic relations: %+n with all {name} factions"
    for level, order in (
        ("ulu_garden_1", ["ulu_tip_morr", "ulu_tip_no_corpses", VAMPIRIC + "_bad"]),
        ("ulu_crypt_1", ["ulu_tip_bodies", VAMPIRIC, "wh3_main_effect_corruption_vampiric_adjacent_provinces",
                         "ulu_crypt_empire", "ulu_crypt_bretonnia", "ulu_crypt_kislev"]),
    ):
        assert Counter(r[1] for r in tables["building_effects_junction"] if r[0] == level) == Counter(order)
        ranks = [by_key[key][2] for key in order]
        assert ranks == sorted(set(ranks))
    assert texts["incidents_localised_description_ulu_intro_garden"] == (
        "This morning the priests of Morr received a complaint about an error in the burial register.\n\n"
        "It was signed by the deceased.")
    for key, text in (("morr", "Raise Dead is unavailable in this region."),
                      ("no_corpses", "Battles fought in this region yield no Corpses."),
                      ("bodies", "+100 Corpses per turn (this province)")):
        assert texts["effects_description_ulu_tip_" + key] == f"[[col:green]]{text}[[/col]]"
    assert texts["effects_additional_tooltip_details_localised_description_ulu_tip_morr"] == (
        "The priests of Morr prevent armies of the Vampire Counts and Vampire Coast from raising the dead here.")
    print("PASS  Garden and crypt wording, priorities, colours, corruption sources and diplomatic targets")


def check_sotek(tables, texts, vanilla):
    title = "A Sacrificial Pit of Sotek"
    assert texts["incidents_localised_title_ulu_intro_sotek"] == title
    assert texts["incidents_localised_description_ulu_intro_sotek"] == (
        "The Skaven have sent an envoy to demand the return of their chieftain.\n\n"
        "The priests of Sotek have asked which part.")
    assert texts["effects_additional_tooltip_details_localised_description_ulu_tip_sacrifice"] == (
        "A sacrifice is made whenever a Skaven army is defeated in this or an adjacent province.")
    assert texts["effects_description_ulu_tip_sacrifice"] == (
        "[[col:green]]Skaven corruption −30 per sacrifice (local province)[[/col]]")
    assert texts["effects_description_ulu_tip_sotek_adjacent"] == (
        "[[col:green]]Skaven corruption −20 per sacrifice (adjacent provinces)[[/col]]")
    chief = "wh2_main_lzd_cha_skink_chief_0"
    units = "armed_citizenry_units_to_unit_groups_junctions"
    assert any(row[2] == chief for row in read_table(vanilla[units], units))
    ranks = {k: rank for k, _, rank, *_ in tables["effects"]}
    for stage, key in enumerate(("sotek", "sotek2", "sotek3", "sotek4"), 1):
        chain, level = "ulu_" + key, "ulu_" + key + "_1"
        assert texts["building_chains_encyclopedia_name_" + chain] == title
        assert texts["building_culture_variants_name_" + level + "wh2_main_rogue"] == title
        assert texts["building_chains_chain_tooltip_" + chain] == "Cult of Sotek"
        story = texts["building_short_description_texts_short_description_" + level]
        assert ("Skink Chief" in story) == (stage == 4)
        roster = [row[2] for row in tables[units] if row[3] == level]
        expected = ["wh2_dlc12_lzd_inf_skink_red_crested_0"] * min(3, stage)
        assert roster == expected + ([chief] if stage == 4 else [])
        visible = ["ulu_tip_sacrifice"]
        if stage >= 3:
            visible.append("ulu_tip_sotek_adjacent")
        if stage < 4:
            visible.append("ulu_tip_cohorts_" + key)
            assert texts["effects_description_" + visible[-1]] == f"[[col:yellow]]Sacrifices made {stage}/4.[[/col]]"
        assert sorted((row[1] for row in tables["building_effects_junction"] if row[0] == level),
                      key=ranks.get) == visible
    print("PASS  Four Pit stages, sacrifice counters, hidden upgrades and native Skink Chief")


def check_workshop(tables, texts):
    """Both versions share the training, ammunition and native local rank effect."""
    tip = "effects_description_ulu_tip_"
    eye = "effects_additional_tooltip_details_localised_description_ulu_tip_"
    label = "cdir_events_dilemma_choice_details_localised_choice_label_ulu_workshop"
    assert texts[label + "FIRST"] == "Endow the workshop for 3,000 gold"
    assert texts[label + "_no0FIRST"] == "Ask for time"
    assert texts[label + "SECOND"] == texts[label + "_no0SECOND"] == "Let them go"
    assert texts["character_trait_levels_onscreen_name_ulu_dwarfen_tuition"] == "Dwarfen Tuition"
    assert texts[tip + "decision_workshop"] == (
        "[[col:yellow]]A dilemma is triggered after 5 turns without recruiting artillery in this province (0/5).[[/col]]")
    assert texts[eye + "decision_workshop"] == (
        "Completing local or global artillery recruitment in this province resets the count. "
        "Queuing or cancelling an order has no effect.")
    assert texts[tip + "range"] == (
        "[[col:green]]Lords first recruited in this province grant +5%% range and +10%% reload skill to artillery in their army[[/col]]")
    assert texts[eye + "range"] == (
        "The Lord keeps this bonus permanently. It applies to all artillery in the Lord’s army, wherever it was recruited.")
    assert texts[tip + "munitions"] == "[[col:green]]Artillery ammunition +100%% when defending this settlement[[/col]]"
    ranks = {key: rank for key, _, rank, *_ in tables["effects"]}
    prices = {row[0]: row[4] for row in tables["building_levels"]}
    for phase in ("workshop", "guild"):
        level = "ulu_" + phase + "_1"
        assert prices[level] == 4 * 750
        assert texts["building_chains_chain_tooltip_ulu_" + phase] == "Engineers’ Guild"
        rows = [row for row in tables["building_effects_junction"] if row[0] == level]
        assert [row[2:5] for row in rows if row[1] == "ulu_gunners"] == [("foreign_building_to_province", 4, 4)]
        expected = ["ulu_gunners", "ulu_tip_munitions", "ulu_tip_range"]
        if phase == "workshop":
            expected.append("ulu_tip_decision_workshop")
        assert sorted((row[1] for row in rows), key=ranks.get) == expected
    print("PASS  Workshop and endowed Guild, recruit ranks, eye details, hidden decision and prices")


def check_akshina(tables, texts):
    """Pin the complete player-facing text, including the single eye detail."""
    story = ("An innkeeper has rented his best room to three men from Kislev. "
             "They paid for a year in advance and asked for a view of the road.")
    assert texts["incidents_localised_description_ulu_intro_akshina"] == story
    assert texts["building_short_description_texts_short_description_ulu_akshina_1"] == story
    assert texts["building_chains_encyclopedia_description_ulu_akshina"] == story
    assert texts["building_chains_chain_tooltip_ulu_akshina"] == "The Akshina"
    assert TRAINING == (5, 20)
    rows = [
        ("expose", "green", "Enemy ambushes in this and adjacent regions are revealed and broken at the start of your turn."),
        ("kislev", "red", "Kislevite factions can see your armies in this region."),
        ("raided", "red", "The safe house closes if this settlement is sacked or an enemy Hero succeeds in an action in this region."),
        ("training", "yellow", "Each of your Lords in this province has a 5%% chance to gain a trait at the start of your turn, "
                               "rising to 20%% in a settlement."),
    ]
    order = {key: rank for key, _, rank, *_ in tables["effects"]}
    actual = [row[1] for row in tables["building_effects_junction"] if row[0] == "ulu_akshina_1"]
    assert sorted(actual, key=order.get) == ["ulu_tip_" + key for key, _, _ in rows]
    details = "effects_additional_tooltip_details_localised_description_ulu_tip_"
    for key, colour, line in rows:
        assert texts["effects_description_ulu_tip_" + key] == f"[[col:{colour}]]{line}[[/col]]"
        assert (details + key in texts) == (key == "training")
    assert texts[details + "training"] == (
        "Each Lord leading an army is checked separately. A Lord can only gain this trait once.")
    assert next(row[4] for row in tables["building_levels"] if row[0] == "ulu_akshina_1") == 4 * 500
    print("PASS  Safe House story, effect order, colours, training odds and eye keep the reward secret")


def check_manann(tables, texts):
    try:
        add_bundles(passage=("force", "The Temple Road"))
    except ValueError as exc:
        assert "passage" in str(exc)
    else:
        raise AssertionError("The temple overwrote the Burrow’s regional effect")
    assert BUNDLES["passage"] == ("region", "The tunnel roads")

    story = "Before the tide turns, every master in the harbour brings a silver coin to the steps of the sea god."
    for field in ("incidents_localised_description_ulu_intro_manann",
                  "building_short_description_texts_short_description_ulu_manann_1",
                  "building_chains_encyclopedia_description_ulu_manann"):
        assert texts[field] == story
    assert texts["building_chains_chain_tooltip_ulu_manann"] == "Cult of Manann"
    assert next(r[4] for r in tables["building_levels"] if r[0] == "ulu_manann_1") == 4 * 625
    expected = [
        ("ulu_tip_tides", "green", "Campaign movement range: +30%% for own armies starting their turn in this province"),
        ("ulu_tip_shelter", "green", "Your armies are immune to attrition in this province’s coastal waters and adjacent sea regions."),
        ("ulu_tip_port", "red", "The temple closes if this settlement is sacked or its port is destroyed."),
    ]
    order = {r[0]: r[2] for r in tables["effects"]}
    actual = [r[1] for r in tables["building_effects_junction"] if r[0] == "ulu_manann_1"]
    assert sorted(actual, key=order.get) == [k for k, _, _ in expected]
    for key, colour, line in expected:
        assert texts["effects_description_" + key] == f"[[col:{colour}]]{line}[[/col]]"
        detail = texts.get("effects_additional_tooltip_details_localised_description_" + key)
        assert detail == ("Armies sailing into these waters are protected even if they began their turn elsewhere. "
                          "This includes attrition caused by a False Beacon." if key == "ulu_tip_shelter" else None)
    for key, scope, title in (("ulu_temple_road", "force", "The Temple Road"),
                              ("ulu_manann", "force", "Manann’s Blessing"),
                              ("ulu_passage", "region", "The tunnel roads")):
        assert [(r[3], r[2]) for r in tables["effect_bundles"] if r[0] == key] == [(scope, title)]
        for field in ("title", "description"):
            assert texts[f"effect_bundles_localised_{field}_{key}"] == title
    print("PASS  Manann story, movement, protection eye and port warning, separate army and regional effects")


def check_dragon(tables, texts):
    story = "The knight has held the crossing since the death of the last Count. He was the last Count."
    for key in ("incidents_localised_description_ulu_intro_dragon",
                "building_short_description_texts_short_description_ulu_dragon_1",
                "building_chains_encyclopedia_description_ulu_dragon"):
        assert texts[key] == story
    for phase, gold in (("dragon", 5000), ("keep", 1250)):
        assert texts["building_chains_chain_tooltip_ulu_" + phase] == "Blood Dragons"
        assert [r[4] for r in tables["building_levels"] if r[0] == f"ulu_{phase}_1"] == [4 * gold]
    order = {r[0]: r[2] for r in tables["effects"]}
    lines = [r[1] for r in tables["building_effects_junction"] if r[0] == "ulu_dragon_1"]
    assert sorted(lines, key=order.get) == ["ulu_tip_tithe", "ulu_tip_challenge"]
    assert all("effects_additional_tooltip_details_localised_description_" + k not in texts for k in lines)
    assert texts["effects_description_ulu_tip_tithe"] == (
        "[[col:red]]Campaign movement range: −50%% for own armies starting their turn in this region[[/col]]")
    for kind in ("dragon", "dragon_no1"):
        assert "At the crossing" in texts["dilemmas_localised_description_ulu_" + kind]
        first = texts["campaign_payload_ui_details_description_ulu_" + kind + "FIRST"]
        assert first == texts["cdir_events_dilemma_choice_details_localised_choice_title_ulu_" + kind + "FIRST"]
        for detail in ("Blood Knights", "+10 Vampiric corruption", "locally in this province",
                       "permanent +10% to melee attack and melee defence"):
            assert detail in first
    labels = "cdir_events_dilemma_choice_details_localised_choice_label_ulu_dragon"
    assert texts[labels + "SECOND"] == "Pay the tithe of 2,500 gold"
    assert texts[labels + "_no1SECOND"] == "Ask for time"
    print("PASS  Blood Dragon discovery, toll, both choices and independent demolition prices")


def check_tooltips(tables, texts, vanilla, mod):
    check_garden(tables, texts, vanilla)
    check_sotek(tables, texts, vanilla)
    check_workshop(tables, texts)
    check_akshina(tables, texts)
    check_manann(tables, texts)
    check_dragon(tables, texts)
    items = LOCATIONS + OUTCOMES
    assert len(LOCATIONS) == 71 and len(OUTCOMES) == 310
    assert sum(x.key.startswith("bell") for x in items) == 221
    levels = {"ulu_" + x.key + "_1": x for x in items}
    copies = {r[0] for r in tables["building_levels"] if r[0].startswith("ulu_reflect_")}
    assert len(copies)>500
    assert set(levels) | copies | {"ulu_empty_reflection_1", "ulu_cairn_muster"} == {r[0] for r in tables["building_levels"]}
    icons = {r[1] for r in read_table(vanilla["effects"], "effects")}
    added = {e for e in tables["effects"] if e[0].startswith("ulu_tip_")}
    display = {e[0] for e in added}
    assert all(e[1] == e[3] and e[1] in icons and e[2] > 0 for e in added)
    assert len(added) == len(display)
    for key in display:
        label = texts["effects_description_" + key]
        if key == "ulu_tip_exchange_loot":
            assert label == "[[col:green]]Income from post-battle loot: +50%%\n(your armies in this province)[[/col]]"
            continue
        if key == "ulu_tip_alignment":
            assert label.startswith("[[col:yellow]]An Unfortunate Alignment[[/col]]\n[[col:red]]")
            assert label.endswith("[[/col]]") and label.count("[[") == 4 and label.count("\n") == 1
            assert label.count("%") == 2 and "%%" in label
            continue
        if key == "ulu_tip_company_winds":
            assert label == "[[col:green]]Winds of Magic reserve capacity: +10\n(all Vampire Counts armies in this province, including enemies)[[/col]]"
            continue
        if key == "ulu_tip_winds":
            assert label == "[[col:green]]Winds of Magic reserve capacity: +30 for 5 turns\n(your armies starting their turn in this region)[[/col]]"
            continue
        if key == "ulu_tip_crown_stealth":
            assert label == "[[col:green]]Stealth +1\n(all armies in this province, including enemies)[[/col]]"
            continue
        if key == "ulu_tip_crow":
            assert label == ("[[col:yellow]]While an enemy Hero is in your territory\n"
                             "3%% chance of an event at the start of your turn.[[/col]]")
            continue
        if key == "ulu_tip_bell_spell":
            assert label == ("[[col:green]]Army ability The Dreaded Thirteenth Spell\n"
                             "(1 use per battle when defending this settlement)[[/col]]")
            continue
        if key == "ulu_tip_dance_defence":
            assert label == ("[[col:green]]Melee defence: +10, leadership: +15, ammunition: +50%%\n"
                             "(armies defending this settlement)[[/col]]")
            continue
        if key in native.TIPS | {"ulu_tip_bell_winds"} and "\n" in label:
            assert re.fullmatch(r"\[\[col:green\]\][^\[\]\n]+\n\([^\[\]\n]+in this province\)\[\[/col\]\]", label), label
        else:
            assert re.fullmatch(r"\[\[col:(green|yellow|red)\]\][^\[\]\n]+\[\[/col\]\]", label), label
        assert "%" not in label.replace("%%", ""), label
    for name, data in tables.items():
        if name in ("building_effects_junction", "effects", "effects_additional_tooltip_details"):
            continue
        assert not any(display.intersection(row) for row in data), name
    # Bindings must resolve to visible, distinct row captions for live updates.
    assert b"ulu_building_tooltips" in mod
    binding = re.search(rb"    tooltip_keys = \{([^\n]+)\}", mod)
    assert binding
    bindings = dict(re.findall(r'(\w+)="(\w+)"', binding[1].decode()))
    assert {"tolls", "receipts", "flasks", "paid", "scrap", "guard", "risk", "rising",
            "decision_muster", "decision_workshop", "roll_call", "dinner"} <= bindings.keys()
    assert all(row[1] != EVENT for row in tables["building_effects_junction"]), "Generic event warning"
    labels = []
    for key, effect in bindings.items():
        assert effect == "ulu_tip_" + key and effect in display
        labels.append(texts["effects_description_" + effect])
    assert len(set(labels)) == len(labels)
    # The UI binding table is the only permitted script reference.
    assert b"ulu_tip_" not in re.sub(rb"    tooltip_keys = \{[^\n]+\}", b"", mod)
    assert not any(token in mod.split(b"local tooltip_keys\n", 1)[1].split(
        b"-- Expanded preview.", 1)[0] for token in
        (b"random_", b"set_saved_value", b"transform(", b"region_effect(", b"offer("))
    details = set()
    for key, icon, option in tables["effects_additional_tooltip_details"]:
        assert key in display and key not in details and option is None
        assert icon == "ui/campaign ui/effect_bundles/" + next(e[1] for e in added if e[0] == key)
        text = texts["effects_additional_tooltip_details_localised_description_" + key]
        assert text.strip() and "[[" not in text
        details.add(key)
    conditions = {k for _, k, _, _ in tables["building_effect_context_expressions"]}
    for key in conditions:
        label = texts["building_effect_context_expressions_display_text_" + key]
        if key == "ulu_prophecy":
            assert label == "At 100 Control with no corruption"
        else:
            assert label.startswith("When ")
    rows, rosters = defaultdict(list), defaultdict(Counter)
    for level, key, scope, a, b, z, condition in tables["building_effects_junction"]:
        if condition == "ulu_wreck_ashore":
            assert level not in levels and key == "wh_main_effect_economy_gdp_trade_sea"
            assert (scope, a, b, z) == ("building_to_building_own", 200, 200, 0)
        else:
            assert level in levels and z == 0 and a == b
        if key in display or key in (EVENT, EXPENSIVE):
            assert scope == SCOPE and a == 1
            if condition and key in display:
                assert key in bindings.values(), key
        rows[level].append((key, scope, a, condition))
    assert display == {k for entries in rows.values() for k, *_ in entries if k.startswith("ulu_tip_")}
    assert conditions == {c for entries in rows.values() for *_, c in entries if c.startswith("ulu_")}
    for _, _, unit, level in tables["armed_citizenry_units_to_unit_groups_junctions"]:
        rosters[level][unit] += 1
    from sixth_records import PERMISSIONS, GROUP
    units = {u for counts in rosters.values() for u in counts}
    old=set(read_table(vanilla[PERMISSIONS],PERMISSIONS))
    assert {p for p in tables[PERMISSIONS] if p[1]==GROUP} == {(u,GROUP) for u in units}-old
    assert len(rosters)==94+len(copies), len(rosters)
    for k in copies:
        assert rosters[k] == Counter({k[len("ulu_reflect_"):-2]:1})
    assert len({x.art for x in items if x.units})==47
    assert not any("Additional garrison" in text or "Garrison   " in text for text in texts.values())
    assert b'building_info_garrison_effects' not in mod
    for level, item in levels.items():
        description = texts["building_short_description_texts_short_description_" + level]
        assert description != item.rules and "[[" not in description and len(description) < 260
        assert rosters[level] == Counter(item.units)
        entries = rows[level]
        assert len(entries) == len({(k, c) for k, _, _, c in entries}), level
        mechanical = [(k, sc, n, c) for k, sc, n, c in entries if k not in display and k not in (EVENT, EXPENSIVE)]
        assert mechanical == [(*EFFECTS[k], n, condition[0] if condition else "") for k, n, *condition in item.effects]
        assert ("ulu_tip_"+item.key+"_guard", SCOPE, 1, "") not in entries
        if item.key.startswith("bell"):
            assert ("ulu_tip_cost_" + str(item.cost), SCOPE, 1, "") in entries
            assert f"{item.cost//4:,} gold" in texts["effects_description_ulu_tip_cost_" + str(item.cost)]
        if item in LOCATIONS:
            intro = texts["incidents_localised_description_ulu_intro_" + item.key]
            if item.key in ("akshina", "manann", "dragon", "dancers", "cask", "cairn", "gyro", "zoo", "loft", "kitchen", "arrears", "plaque", "guardians", "brood", "bell", "prophet", "wreck"):
                assert intro == item.story
            else:
                assert intro.startswith(item.story + "\n\n") and len(intro) > len(item.story) + 20

    def effects(place):
        return {k.removeprefix("ulu_tip_"): c for k, _, _, c in rows["ulu_" + place + "_1"]}
    check_main_notices(effects, texts, tables, mod)
    story = ("A preacher has persuaded hundreds of Flagellants that the world ends on Tuesday. "
             "The town has never been so well behaved.")
    assert texts["incidents_localised_description_ulu_intro_prophet"] == story
    assert texts["effects_additional_tooltip_details_localised_description_ulu_tip_fervour"] == (
        "The Prophet adds 4 Flagellants to the garrison. This increases to 6 at −25 Control or below and 8 at −50 or below.")
    for phase, income, count in (("prophet", -10, 4), ("penitents", -25, 4), ("zeal", -25, 6),
                                 ("frenzy", -25, 8), ("last_stand", -10, 8), ("last_stand_unrest", -25, 8)):
        level = f"ulu_{phase}_1"
        assert texts["building_short_description_texts_short_description_" + level] == story
        assert rosters[level] == Counter({"wh_dlc04_emp_inf_flagellants_0": count})
        assert levels[level].cost == 3000
        assert ("wh_main_effect_economy_gdp_mod_all", "foreign_building_to_region_own_seen", income, "") in rows[level]
        notices = {"prophet_order", "prophet_cost", "wh_main_effect_economy_gdp_mod_all"}
        if phase.startswith("last_stand"):
            notices |= {"congregation_held", "congregation_enemy"}
        else:
            notices |= {"faith", "fervour", "prophecy"}
            assert effects(phase)["faith"] == "PublicOrderLessThan0"
            assert effects(phase)["prophecy"] == "ulu_prophecy"
        assert len(rows[level]) == len(notices) and effects(phase).keys() == notices
    assert ("wh_main_effect_economy_gdp_mod_all", "ulu_shrine_income", 5, "") in rows["ulu_order_1"]
    assert texts["campaign_effect_scopes_localised_text_ulu_shrine_income"] == "\n(local province)"
    assert "750 gold" in texts["effects_description_ulu_tip_prophet_cost"]
    assert "8 Flagellants" in texts["campaign_payload_ui_details_description_ulu_doomSECOND"]
    print("PASS  Prophet income, native garrisons, conditional prompts, objective and demolition price")
    story = "The bellringer has locked the tower and cut the rope. Tonight the bell rang again."
    assert texts["incidents_localised_description_ulu_intro_bell"] == story
    for step in range(221):
        name = f"bell{step or ''}"
        assert texts[f"building_short_description_texts_short_description_ulu_{name}_1"] == story
        price = 1300 + 13*step
        assert list(effects(name)) == ["receipts", "bell_winds", "swing", "ring", "tolls", "tenth",
                                      "loss", f"cost_{price*4}"]
        for k in effects(name):
            hint = texts["effects_description_ulu_tip_" + k]
            detail = texts.get("effects_additional_tooltip_details_localised_description_ulu_tip_" + k, "")
            assert not re.search(r"strokes|pull down|let it ring|grey seer|capital|defend|assault|cracked|walls|stormvermin",
                                 hint + detail, re.I)
        assert texts["effects_description_ulu_tip_cost_" + str(price*4)] == f"[[col:red]]Demolition cost {price:,} gold[[/col]]"
    assert set(effects("cracked")) == {"bell_spell", "bell_winds", EFFECTS["skaven"][0]}
    assert "The Dreaded Thirteenth Spell" in texts["effects_description_ulu_tip_bell_spell"]
    assert "Scratching at the Bricks" == texts["incidents_localised_title_ulu_breach"]
    assert "The Thirteenth Toll" == texts["incidents_localised_title_ulu_bell_assault"]
    print("PASS  221 tower descriptions, prices and advance notices, no spent notices on the Cracked Bell")
    for level in ("ulu_cask_1", "ulu_rest_1"):
        assert ("ulu_progress_receipts", SCOPE, 200, "") in rows[level]
        assert rosters[level] == Counter({"wh_dlc06_dwf_inf_bugmans_rangers_0": 2})
    assert "seal intact" in texts["building_short_description_texts_short_description_ulu_rest_1"]
    assert not any(k.endswith("ulu_tip_decision_cask") for k in details)
    assert rows["ulu_zoo_1"] == [
        ("ulu_progress_receipts", SCOPE, 200, ""),
        ("wh_main_effect_province_growth_building", "foreign_building_to_province", -40, ""),
        ("ulu_tip_risk", SCOPE, 1, ""),
    ]
    assert "ulu_tip_risk" in details
    assert texts["effects_description_ulu_tip_risk"] == (
        "[[col:yellow]]Control determines the chance of an event at the start of your turn.[[/col]]")
    assert texts["effects_description_ulu_progress_risk"] == (
        "[[col:yellow]]%n% chance of an event at the start of your turn.[[/col]]")
    assert texts["effect_bundles_localised_title_ulu_menagerie"] == "The Abandoned Menagerie"
    assert texts["effects_additional_tooltip_details_localised_description_ulu_tip_risk"] == (
        "Chance of an event at the start of your turn:\n0 Control or higher: 0%\n−50 to −1 Control: 10%\nBelow −50 Control: 25%")
    assert "Fear and +25 bonus vs Large" in texts["incidents_localised_description_ulu_escape"]
    story = ("The birds can carry a blackpowder charge across a battlefield. "
             "The engineer has yet to convince them that the return journey is unnecessary.")
    assert texts["incidents_localised_description_ulu_intro_loft"] == story
    assert texts["building_short_description_texts_short_description_ulu_loft_1"] == story
    assert texts["building_chains_encyclopedia_description_ulu_loft"] == story
    assert texts["building_chains_chain_tooltip_ulu_loft"] == "Imperial Pigeon Post"
    assert texts["effect_bundles_localised_title_ulu_birds"] == "The Pigeon Loft"
    assert texts["effect_bundles_localised_description_ulu_birds"] == "The Pigeon Loft"
    assert not rosters["ulu_loft_1"]
    loft = [
        ("pigeons", "green", "Grants 3 uses of the army ability ‘Pigeon Bomb’ when defending this settlement."),
        ("pigeon_hero", "green", "Heroes recruited in this province gain a permanent trait."),
        ("siege", "yellow", "20%% chance of an event at the start of your turn if this settlement is under siege."),
        ("sack", "red", "This location is removed if the settlement is sacked."),
    ]
    assert rows["ulu_loft_1"] == [("ulu_tip_" + k, SCOPE, 1, "") for k, _, _ in loft]
    for key, colour, line in loft:
        assert texts["effects_description_ulu_tip_" + key] == f"[[col:{colour}]]{line}[[/col]]"
        assert "ulu_tip_" + key not in details
    assert "effects_description_ulu_tip_misfire" not in texts
    assert texts["character_trait_levels_onscreen_name_ulu_bird"] == "A Bird in Hand"
    assert texts["character_trait_levels_explanation_text_ulu_bird"] == "Recruited in a province with a Pigeon Loft."
    assert texts["character_trait_levels_colour_text_ulu_bird"] == "The difficult part is persuading it to stay away."
    assert texts["effects_description_ulu_loft_charge"] == "Pigeon Bomb (3 per battle)"
    assert texts["effects_description_ulu_bird_charge"] == "Pigeon Bomb (1 per battle)"
    print("PASS  The Pigeon Loft gives the siege chance and hides the Hero reward until recruitment")
    story = "The cook has opened his doors to the wounded. He could swear he’s seen that splinter before."
    assert texts["incidents_localised_description_ulu_intro_kitchen"] == story
    assert texts["building_short_description_texts_short_description_ulu_kitchen_1"] == story
    assert texts["building_chains_encyclopedia_description_ulu_kitchen"] == story
    kitchen = [("ulu_tip_" + k, SCOPE, 1, "") for k in ("meals", "dinner", "joints")]
    assert rows["ulu_kitchen_1"] == kitchen and not rosters["ulu_kitchen_1"]
    assert rows["ulu_regulars_1"] == [
        ("wh_main_effect_province_growth_building", "foreign_building_to_province", -30, ""),
        *kitchen, ("ulu_tip_stock", SCOPE, 1, "")]
    assert rosters["ulu_regulars_1"] == Counter({"wh3_main_ogr_inf_ogres_0": 3})
    assert texts["effects_description_ulu_tip_meals"] == (
        "[[col:green]]Casualty replenishment rate +20%% (own armies in this region)[[/col]]")
    for key in ("meals", "dinner", "joints", "stock"):
        assert "ulu_tip_" + key not in details
        assert not re.search(r"Ogre|Maneater|farm|tavern|Late Sitting", texts["effects_description_ulu_tip_" + key], re.I)
    first = texts["incidents_localised_description_ulu_feast"]
    assert "3 units of Ogre Bulls" in first and "30" in first and "Maneaters" not in first
    assert "Maneaters (Ogre Pistols)" in texts["incidents_localised_description_ulu_dinner"]
    print("PASS  The Kitchen reveals each reward at its own feast and lists three native defenders")
    toll = [
        ("toll", "green", "Campaign movement range −50%% for enemy armies starting their turn in this region"),
        ("deduction", "red", "At the start of your turn, you pay a toll equal to 40%% of this region’s building income."),
        ("paid", "yellow", "Gold collected (see region effects)"),
        ("decision_arrears", "yellow", "An event is triggered once the collectors have taken 2,000 gold."),
        ("refund", "yellow", "An event is also triggered if the last known Dwarf faction is destroyed before then."),
    ]
    assert rows["ulu_arrears_1"] == [("ulu_tip_" + k, SCOPE, 1, "") for k, _, _ in toll]
    for key, colour, line in toll:
        assert texts["effects_description_ulu_tip_" + key] == f"[[col:{colour}]]{line}[[/col]]"
        assert "ulu_tip_" + key not in details
    story = texts["incidents_localised_description_ulu_intro_arrears"]
    assert story == texts["building_short_description_texts_short_description_ulu_arrears_1"]
    assert story == texts["building_chains_encyclopedia_description_ulu_arrears"]
    assert texts["effects_description_ulu_progress_paid"] == "Gold collected %n/2,000"
    assert not rosters["ulu_arrears_1"] and not rosters["ulu_bridge_1"]
    assert rows["ulu_tollhouse_1"] == rows["ulu_arrears_1"][:1]
    assert rosters["ulu_tollhouse_1"] == Counter({"wh_main_dwf_inf_ironbreakers": 2, "wh_main_dwf_art_organ_gun": 1})
    assert rows["ulu_bridge_1"] == [(*EFFECTS["income"], 20, ""), ("ulu_tip_bridge", SCOPE, 1, "")]
    assert texts["effects_description_ulu_tip_bridge"] == (
        "[[col:green]]Campaign movement range +30%% for own armies starting their turn in this region[[/col]]")
    print("PASS  The Toll gives both triggers, reserves the outcomes for the choice and retires all spent prompts")
    story = ("A merchant has been serving lunch on a tablet of the Old Ones. "
             "The scholars have made an extraordinary discovery beneath a ring of gravy.")
    assert texts["incidents_localised_description_ulu_intro_plaque"] == story
    assert texts["building_short_description_texts_short_description_ulu_plaque_1"] == story
    assert texts["building_chains_encyclopedia_description_ulu_plaque"] == story
    assert texts["effect_bundles_localised_title_ulu_letters"] == "The Gilded Table"
    assert texts["effect_bundles_localised_description_ulu_letters"] == "The Gilded Table"
    assert texts["effects_description_ulu_progress_learned"] == "[[col:yellow]]Technologies completed %n/3[[/col]]"
    assert texts["effects_description_ulu_tip_relations"] == (
        "[[col:red]]Diplomatic relations −10 with Lizardmen for each technology researched[[/col]]")
    assert "effects_description_ulu_tip_learned" not in texts
    priorities = {r[0]: r[2] for r in tables["effects"]}
    research = (*EFFECTS["research"], 40, "")
    assert rows["ulu_plaque_1"] == [research, ("ulu_tip_relations", SCOPE, 1, ""),
                                   ("ulu_tip_decision_plaque", SCOPE, 1, "")]
    for priority, key in enumerate(("ulu_tip_relations", "ulu_tip_decision_plaque"), 61):
        assert priorities[key] == priority and key not in details
    assert rows["ulu_embassy_1"] == [(*EFFECTS["skinks"], 40, "")]
    assert rows["ulu_study_1"] == [research, (*EFFECTS["skinks"], -60, "")]
    assert rosters["ulu_embassy_1"] == Counter({"wh2_main_lzd_inf_chameleon_skinks_0": 2})
    assert not rosters["ulu_plaque_1"] and not rosters["ulu_study_1"]
    returned = texts["campaign_payload_ui_details_description_ulu_plaqueFIRST"]
    kept = texts["campaign_payload_ui_details_description_ulu_plaqueSECOND"]
    for term in ("Lose the research bonus", "+40 diplomatic relations", "2 Chameleon Skinks",
                 "Skink Priest (Heavens)"):
        assert term in returned, term
    for term in ("Research rate +40", "Saurus Oldblood", "6 Saurus Warriors (Shields)",
                 "2 Chameleon Skinks", "2 Stegadons", "−60", "after victory"):
        assert term in kept, term
    print("PASS  Plaque discovery, native research, diplomacy, event notice, choices and Embassy garrison")
    story = "The statues were here before the walls. Every mason swears that yesterday they faced the desert."
    assert texts["incidents_localised_description_ulu_intro_guardians"] == story
    assert texts["building_short_description_texts_short_description_ulu_guardians_1"] == story
    assert texts["building_chains_encyclopedia_description_ulu_guardians"] == story
    for field in ("title", "description"):
        assert texts["effect_bundles_localised_" + field + "_ulu_watch"] == "The Sealed Crypt"
    symbols = {r[0]: r[1] for r in added}
    for key, colour, icon, line in [
        ("statues", "green", "unit_capacity", "Unit capacity +2 for Ushabti"),
        ("statues_bows", "green", "unit_capacity", "Unit capacity +2 for Ushabti (Great Bows)"),
        ("walls", "yellow", "defence", "The Ushabti defend this settlement but cannot sally out."),
        ("silent", "yellow", "defence", "The Ushabti will defend against an assault but cannot join a sally."),
        ("awaken", "yellow", "siege_defence", "An event is triggered when you repel an assault on this settlement."),
        ("awake", "green", "defence", "The guardians also join sallies while this settlement has walls."),
    ]:
        effect = "ulu_tip_" + key
        assert texts["effects_description_" + effect] == f"[[col:{colour}]]{line}[[/col]]"
        assert symbols[effect] == icon + ".png" and effect not in details
    for phase, extra in [("guardians", ["walls", "awaken"]), ("silent", ["silent", "awaken"]), ("awake", ["awake"])]:
        keys = ["ulu_tip_" + key for key in ["statues", "statues_bows", *extra]]
        assert rows[f"ulu_{phase}_1"] == [(key, SCOPE, 1, "") for key in keys]
        assert all(priorities[a] < priorities[b] for a, b in zip(keys, keys[1:]))
    statues = Counter({"wh2_dlc09_tmb_mon_ushabti_0": 4, "wh2_dlc09_tmb_mon_ushabti_1": 2})
    assert rosters["ulu_guardians_1"] == statues and not rosters["ulu_silent_1"]
    assert rosters["ulu_awake_1"] == statues + Counter({"wh2_dlc09_tmb_mon_tomb_scorpion_0": 1})
    print("PASS  Guardians discovery, separate siege notices, capacity rows and native garrisons")
    story = ("The farmer has lost two cows, a sheepdog and most of his floor. "
             "Whatever is under the boards has learnt to answer to the dog’s name.")
    assert texts["incidents_localised_description_ulu_intro_brood"] == story
    assert texts["building_short_description_texts_short_description_ulu_brood_1"] == story
    assert texts["building_chains_encyclopedia_description_ulu_brood"] == story
    pens = ["ulu_tip_" + k for k in ("broods", "hatching", "appetite", "squig_hire", "release")]
    assert rows["ulu_brood_1"] == [(key, SCOPE, 1, "") for key in pens] and not rosters["ulu_brood_1"]
    assert all(priorities[a] < priorities[b] for a, b in zip(pens, pens[1:]))
    assert set(pens).intersection(details) == {"ulu_tip_broods", "ulu_tip_squig_hire"}
    assert "Population Surplus" in texts["effects_description_ulu_tip_hatching"]
    assert "besieged or assaulted" in texts["effects_description_ulu_tip_release"]
    for k in pens:
        for prefix in ("effects_description_", "effects_additional_tooltip_details_localised_description_"):
            assert not any(word in texts.get(prefix+k, "") for word in ("two turns", "8%", "damage", "attacking army"))
    for n, key in enumerate(("loose", "loose_two", "loose_three"), 1):
        assert texts["incidents_localised_title_ulu_" + key] == "A Hole in the Cattle Shed"
        report = texts["incidents_localised_description_ulu_" + key]
        assert f"{n} brood" in report and f"{n * 8}% of its full strength." in report
    print("PASS  Cattle Shed discovery, pens, recruitment details and three post-siege reports")
    for place, key, condition in [
        ("loaf", "decision_loaf", "PublicOrderGreaterThan25"), ("free", "follow_up", ""),
        ("observatory", "winds", "TzeentchCorruption50"), ("lanterns", "lit", "PublicOrderGreaterThan50"),
        ("pits", "rampage", "SkavenCorruption100"), ("caps", "decision_caps", "ulu_surplus_four"),
        ("prophet", "prophecy", "ulu_prophecy"), ("cauldron", "decision_cauldron", "NurgleCorruption50"),
        ("burrow", "breach", "SkavenCorruption100"), ("crown", EXPENSIVE, ""),
    ]:
        assert effects(place)[key] == condition, place
    for place in ("company","guild","growers","squigs","retinue","remains","chapter","consecrated",
                  "barrow","order","keep","launcher","feast","hospital","strain","eyrie","roosted"):
        assert not {EVENT,"flasks","scrap","voice","favours","inquiry","eggs","challenge","prophecy","guard"}.intersection(effects(place)), place
    decisions = {entry[0] for entry in DILEMMAS.values()}
    assert len(decisions) == 36
    special = {"bell": {"tenth"}, "lanterns": {"attack"}, "crown": {"rising", "investigate"}, "dragon": {"challenge"},
               "market": {"convoy"}, "warshrine": {"voice"}, "prophet": {"prophecy"}}
    special_keys = set.union(*special.values())
    stages = {"chick": "nest", "pair": "nest", "zeal": "prophet", "frenzy": "prophet", "penitents": "prophet"}
    for item in items:
        prompts = {key for key in effects(item.key) if key.startswith("decision_") or key in special_keys}
        base = "bell" if item.key.startswith("bell") else stages.get(item.key, item.key)
        expected = special.get(base, {"decision_" + base}) if base in decisions else set()
        assert prompts == expected, (item.key, prompts, expected)
        for key in prompts:
            line = texts["effects_description_ulu_tip_" + key]
            if key == "decision_loaf":
                assert line == "[[col:yellow]]At the start of your turn, the master baker will make you an offer[[/col]]", line
            elif key == "decision_exchange":
                assert "offer you their spoils" in line
            elif key == "decision_muster":
                assert "Pay Parade" in line and "2,000 gold" in line
            elif key == "decision_cask":
                assert line == ("[[col:yellow]]End the turn with one of your Lords in this region "
                                "to trigger an event next turn.[[/col]]")
            elif key == "decision_arrears":
                assert "event" in line and "2,000 gold" in line
            elif key == "decision_plaque":
                assert line == "[[col:yellow]]An event is triggered after your faction researches 3 technologies.[[/col]]"
            elif key == "decision_caps":
                assert line == "[[col:yellow]]An event will be triggered.[[/col]]"
            elif key == "rising":
                assert line == "[[col:yellow]]2%% chance of an event each turn.[[/col]]"
            elif key == "challenge":
                assert line == ("[[col:yellow]]In 3 turns, an event will trigger if one of your Lords "
                                "is in this region.[[/col]]")
            elif key == "investigate":
                assert line == ("[[col:yellow]]End the turn with a Hero outside an army in this region "
                                "to investigate the camp.[[/col]]")
            else:
                assert "dilemma" in line.lower(), (item.key, key)
    for k,v in texts.items():
        if any(x in k for x in ("ulu_loaf", "ulu_intro_loaf", "ulu_free")):
            assert not re.search(r"cult|benefactor|patron|10.{1,5}20|takeover|replaced", v, re.I), v
    for key, terms in {
        "decision_muster": ("5 turns", "defend"), "decision_workshop": ("5 turns", "artillery", "province"),
        "training": ("5%%", "20%%", "turn", "settlement"), "follow_up": ("10–20", "offer"),
        "decision_tank": ("two", "one army"), "decision_range": ("artillery", "garrison"),
        "decision_exchange": ("province", "three wagons", "ruin", "colonised"),
        "exchange_price": ("magic standard", "1,500 gold"), "exchange_empty": ("first victory", "empty-handed"),
        "decision_coach": ("battle", "third"),
        "decision_plaque": ("event", "3 technologies"), "decision_arrears": ("event", "2,000 gold"),
        "vigil": ("defend", "grail knights", "consecrate"), "roll_call": ("next turn", "fourth"),
        "dinner": ("start of your turn", "region", "below full strength after replenishment"),
        "joints": ("event", "3 joints"),
        "pilot": ("construct", "upgrade", "repair", "settlement", "event"),
        "pilot_artillery": ("end the turn", "artillery", "region"),
    }.items():
        label = texts["effects_description_ulu_tip_" + key].lower()
        assert all(term in label for term in terms), (key, label)
    assert "10–20" not in texts["incidents_localised_description_ulu_intro_loaf"]
    assert not re.search(r"cult|benefactor|takeover", texts["effects_description_ulu_tip_follow_up"], re.I)
    assert all(("follow_up" in effects(x.key)) == (x.key == "free") for x in items)
    print("PASS  35 dilemma locations, automatic events, spent triggers, deadlines and retained bakery secrecy")
    for level, amount in CORRECTIONS.items():
        reduction = [row for row in rows[level] if row[0] == REDUCTION]
        assert reduction == [(REDUCTION, "foreign_building_to_region_own_seen", -amount, "")], (level, reduction)
    for key in ("campaign_payload_ui_details_description_", "cdir_events_dilemma_choice_details_localised_choice_title_"):
        assert "+8 Untainted" in texts[key + "ulu_refugees_lzdSECOND"]
    print("PASS  Encampment and Chapel reduce local corruption by 2, Lizardmen Quarter by 8")
    print(f"PASS  {len(levels)} tooltips, {len(display)} display effects, {len(details)} secondary details, {len(units)} defender types")


def gameplay(lua):
    start = lua.index(b"local tooltip_keys\n")
    end = lua.index(b"-- Expanded preview.", start)
    return re.sub(rb"    tooltip_keys = \{[^\n]+\}\n", b"", lua[:start] + lua[end:])


def compare_gameplay(root, files, scripts, script, read_text, version):
    release = json.loads((root / "workshop" / version / "release.json").read_text())
    pack = root / "dist-preview" / version / release["pack"]
    assert release["release"] == version and sha256(pack.read_bytes()).hexdigest() == release["sha256"]
    baseline = dict(scripts(pack, 3, re.compile(".*")))
    assert files.keys() == baseline.keys()

    def retained(path, blob):
        if path == script:
            return gameplay(blob)
        if path.endswith(".loc"):
            return {k: v for k, v in read_text(blob).items() if not k.startswith((
                "effects_description_ulu_tip_", "effects_additional_tooltip_details_localised_description_ulu_tip_",
                "incidents_localised_description_ulu_intro_"))}
        if path.startswith("db/"):
            name = path.split("/")[1].removesuffix("_tables")
            if name in ("building_effects_junction", "effects", "effects_additional_tooltip_details"):
                index = 1 if name == "building_effects_junction" else 0
                return [row for row in read_table(blob, name)
                        if not row[index].startswith("ulu_tip_") and row[index] != EVENT]
        return blob

    for path, before in baseline.items():
        if before != files[path]:
            assert retained(path, before) == retained(path, files[path]), path
    print(f"PASS  {version} gameplay Lua, gameplay tables, art, dilemmas and saves retain the same definitions")


def compare_release(root, tables, scripts, path_in_pack, mod):
    record = json.loads((root / "workshop/r2/release.json").read_text())
    pack = root / "dist-preview/r2" / record["pack"]
    if record["release"] != "r2" or not pack.exists():
        print("SKIP  local r2 baseline unavailable")
        return
    assert sha256(pack.read_bytes()).hexdigest() == record["sha256"]
    original = dict(scripts(pack, 3, re.compile(re.escape(path_in_pack))))[path_in_pack]
    # Exclude only the UI chunk, its generated bindings and three function aliases.
    # An edit to any of the existing placement or story code must be reviewed.
    renderer = mod[mod.index(b"-- The campaign owns every value."):mod.index(b"-- Expanded preview.")]
    assert mod.count(renderer) == 1
    gameplay = re.sub(rb"    tooltip_keys = \{[^\n]+\}\n", b"", mod.replace(renderer, b""))
    for line in (b"third.escape_risk = risk", b"fourth.trade_share = trade_share",
                 b"fourth.no_slavers = no_slavers"):
        gameplay = gameplay.replace(b"    " + line + b"\n", b"")
    assert original == gameplay, "The existing campaign script changed"
    for path, blob in scripts(pack, 3, re.compile(r"db/.+")):
        name = path.split("/")[1].removesuffix("_tables")
        before = read_table(blob, name)
        after = tables[name]
        if name == "building_effects_junction":
            # r2 and r2.1 had the sign reversed on these three rows only.
            for level, amount in CORRECTIONS.items():
                old = (level, REDUCTION, "foreign_building_to_region_own_seen", amount, amount, 0, "")
                assert before.count(old) == 1, level
                before[before.index(old)] = (*old[:3], -amount, -amount, *old[5:])
            after = [row for row in after if not row[1].startswith("ulu_tip_") and row[1] not in (EVENT, EXPENSIVE)]
        elif name == "effects":
            after = [row for row in after if not row[0].startswith("ulu_tip_")]
            # The artillery rank was hidden. The housing bill was coloured green.
            before = [(k, i, 1 if k == "ulu_gunners" else p, neg, cat, good and k != "ulu_progress_bill")
                      for k, i, p, neg, cat, good in before]
        assert before == after, name
    print("PASS  retained r2 SHA-256, unchanged campaign script and only three corrected gameplay rows")


def check_existing(root, files, scripts, script, read_text):
    """Keep the frozen release comparisons and check each retained record in this expansion."""
    archived = retained(root, files, scripts, script, read_text, "r2.4")
    retained(root, files, scripts, script, read_text, "r2.5")
    return archived


def retained(root, files, scripts, script, read_text, tag):
    release=json.loads((root/"workshop"/tag/"release.json").read_text())
    archive=root/"dist-preview"/tag/release["pack"]
    assert sha256(archive.read_bytes()).hexdigest()==release["sha256"]
    old=dict(scripts(archive,3,re.compile(".*")))
    guards = {"ulu_tip_"+x.key+"_guard" for x in LOCATIONS+OUTCOMES if x.units}
    for path,blob in old.items():
        if path==script:
            for key in re.findall(rb'    register\("[^\n]+',blob):
                assert key in files[path],key
        elif path.endswith(".loc"):
            after=read_text(files[path])
            for k,v in read_text(blob).items():
                if k.removeprefix("effects_description_") not in guards:
                    if "ulu_horsesFIRST" in k:
                        v=v.replace("The Emperor’s Wrath", "The Last Tram to Nuln")
                    assert after.get(k)==v,k
        elif path.startswith("db/"):
            name=path.split("/")[1].removesuffix("_tables")
            before=Counter(row for row in read_table(blob,name) if not guards.intersection(row))
            removed=before-Counter(read_table(files[path],name))
            if name in ("land_units","unit_variants"):
                from locations import WYVERN
                assert all(WYVERN in r for r in removed)
            else:
                assert not removed, (name,list(removed)[:2])
        else:
            assert files[path]==blob,path
    print(f"PASS  {tag} retained buildings, garrisons, events, keys, notices and illustrations")
    return old
