"""Check the expanded pack against installed WH3 data and campaign scripts."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import sys
import subprocess

from build_preview import OUTPUT, ROOT, SCHEMA, SCRIPT, build, encode_pack, encode_table, encode_text, rows
from locations import LOCATIONS, OUTCOMES, GOAT, WITNESSES, KEEPERS, LOCKSMITH, MASQUE, ECHOES, CASKGUARD, BELLRINGERS
from check_wardancers import before_wardancers, check_wardancers
from check_locksmith import check_locksmith
from check_caskguard import before_regiment, check_caskguard
from check_bellringers import before_bellringers, check_bellringers
from check_cairn import before_cairn, check_cairn
from training import LESSONS
from check_native import check_training
import exchange
import ledger
from seventh_records import ROSTER, CASTS, POWERS, files as seventh_files
from check_art import before_redraw, check_art
from check_tooltips import (check_tooltips, compare_release, compare_gameplay, check_existing,
                            check_location_review, check_crown_review, check_local_reviews)
from sixth_records import DEFENDERS, ABILITIES, LORES, PERMISSIONS, PHASES, SPELLS, files as defender_files

sys.path.insert(0, str(ROOT / "tests"))
from check import run_campaign, scripts


from records import REFERENCE, read_table, read, string


def read_text(blob):
    data = BytesIO(blob)
    assert data.read(6) == b"\xff\xfeLOC\0" and read(data, "I") == 1
    result = {}
    for _ in range(read(data, "I")):
        key, text = string(data, True), string(data, True)
        assert key not in result and text and not read(data, "?")
        result[key] = text
    assert data.read() == b""
    return result


def before_cask(files):
    """Undo just the two payments and their wording for the earlier pack comparisons."""
    loc = "text/db/uncapped_unusual_locations.loc"
    baseline = ROOT / "dist-preview/r2.10/uncapped_unusual_locations.pack"
    original = read_text(dict(scripts(baseline, 3, re.compile(re.escape(loc))))[loc])
    files = before_regiment(files, original, read_text(files[loc]))
    old = files.copy()
    text = read_text(files[loc])
    for key in ("incidents_localised_description_ulu_intro_cask", "effects_description_ulu_tip_decision_cask",
                "building_short_description_texts_short_description_ulu_rest_1",
                "building_chains_encyclopedia_description_ulu_rest"):
        text[key] = original[key]
    old[loc] = encode_text(text)
    path = "db/building_effects_junction_tables/uncapped_unusual_locations"
    effects = read_table(files[path], "building_effects_junction")
    for level in ("ulu_cask_1", "ulu_rest_1"):
        key = (level, "ulu_progress_receipts")
        current = (*key, "region_to_region_own", 200, 200, 0, "")
        effects[effects.index(current)] = (*key, "foreign_building_to_region_own_seen", 500, 500, 0, "")
    old[path] = encode_table("building_effects_junction", effects)
    old[SCRIPT] = files[SCRIPT].replace(b"    third.receipts = {cask=200,zoo=1200}\n", b"").replace(
        b"cm:treasury_mod(site.owner, third.receipts[kind])", b'cm:treasury_mod(site.owner,kind=="cask" and 500 or 1200)')
    assert sha256(encode_pack(old)).hexdigest() == "ddf925a7a6085fb82033eff71e962af52206afb6c90aded79a8e6295eeee77a6"
    return old


def check(folder):
    assert OUTPUT.read_bytes() == build(folder), "Rebuild with python -B preview/build_preview.py first"
    files = dict(scripts(OUTPUT, 3, re.compile(".*")))
    # The location and recruitment reviews predate the artwork pass.
    from check_wreck import before_wreck, check_wreck
    previous_cairn = before_bellringers(before_wreck(files, read_text), scripts, read_text)
    previous_cask = before_cairn(previous_cairn, scripts, read_text)
    reviewed = before_wardancers(before_cask(previous_cask), read_text)
    r210 = check_local_reviews(ROOT, reviewed, scripts, SCRIPT, read_text)
    redraw = check_crown_review(ROOT, r210, scripts, read_text)
    released = check_location_review(ROOT, before_redraw(ROOT, redraw), scripts, read_text)
    previous = check_art(ROOT, reviewed, scripts, released=released)
    archived = check_existing(ROOT, previous, scripts, SCRIPT, read_text)
    for version in ("r2.2", "r2.3"):
        compare_gameplay(ROOT, archived, scripts, SCRIPT, read_text, version)
    mod = files.pop(SCRIPT)
    tables, texts, _ = rows(folder)
    check_wreck(folder, tables, texts)
    check_wardancers(tables, texts, files)
    assert set(tables) == set(SCHEMA)
    assert read_text(files.pop("text/db/uncapped_unusual_locations.loc")) == texts
    pattern = re.compile(r"db/(" + "|".join([*SCHEMA, *REFERENCE]) + r")_tables/data__")
    vanilla = {pattern.fullmatch(path)[1]: blob for path, blob in scripts(folder / "db.pack", 1, pattern)}
    check_caskguard(tables, texts, vanilla, files)
    check_cairn(tables, texts, vanilla)
    check_bellringers(tables, texts, vanilla)
    for name, entries in tables.items():
        path = "db/" + name + "_tables/uncapped_unusual_locations"
        assert read_table(files.pop(path), name) == entries
        original = read_table(vanilla[name], name)
        column = {"building_units_allowed":3,"effect_bonus_value_battle_context_junctions":2,"land_units_to_battle_personalities_junctions":3, "unit_missile_weapon_junctions":2,
                  "character_skill_level_details":4,"character_skill_nodes":4, "character_skills":1, "character_skill_node_sets":3,
                  "campaign_character_art_sets":1,"campaign_character_arts":13,"battlefield_engines":4,
                  "battle_vortexs":11, "melee_weapons":2,"special_ability_phases":2,"building_effect_context_expressions": 1, "mercenary_pool_to_groups_junctions": 2, "campaign_mercenary_unit_character_level_restrictions": 1, "mercenary_unit_groups": 1, "land_units": 7, "main_units": 14, "unit_variants": 1, "projectile_bombardments": 1,
                  "effect_bonus_value_faction_junctions": 1, "effect_bonus_value_subculture_junctions": 1,
                  "effect_bonus_value_military_force_ability_junctions": 1, "dilemmas": 1, "incidents": 1, "cdir_events_dilemma_choice_details": 1,
                  "cdir_events_dilemma_option_junctions": 1, "cdir_events_dilemma_payloads": 2,
                  "effect_bonus_value_ids_unit_sets": 1, "unit_variants_colours": 11,
                  "effect_bonus_value_attrition_record_junctions": 2, "effect_bonus_value_unit_record_junctions": 1, "unit_set_to_unit_junctions": 5}.get(name, 0)
        if name.startswith("effect_bonus_value_unit_set_") or name in (
                    "ui_unit_bullet_point_unit_overrides", "culture_to_battle_animation_tables",
                    "unit_abilities_to_additional_ui_effects_juncs",
                    "special_ability_phases_to_additional_ui_effects_junctions", "special_ability_phase_stat_effects",
                    "unit_set_to_unit_junctions", PERMISSIONS, ABILITIES, LORES, PHASES, SPELLS,
                    "character_skill_nodes_skill_locks","unit_attributes_to_groups_junctions",
                    "special_ability_phase_attribute_effects","special_ability_to_invalid_target_flags",
                    "special_ability_to_invalid_usage_flags","ancillaries_included_agent_subtypes"):

            assert not set(original).intersection(entries)
        elif name == "building_effects_junction":
            # Only the Wreck's conditional port wealth can target a vanilla
            # building. Never replace a vanilla building/effect pair.
            base = {r[0] for r in original}
            assert not {r[:2] for r in original}.intersection(r[:2] for r in entries)
            assert all(r[0] not in base or r[-1] == "ulu_wreck_ashore" for r in entries)
        else:
            assert not {r[column] for r in original}.intersection(r[column] for r in entries), name
        assert len(set(entries)) == len(entries), name
        if name == "building_effects_junction":
            conditions = read_table(vanilla["building_effect_context_expressions"], "building_effect_context_expressions")
            assert {r[-1] for r in entries} <= {""} | {r[1] for r in conditions + tables["building_effect_context_expressions"]}
        if name == "settlement_type_to_building_chains_junctions":
            assert {r[1] for r in entries} == {r[1] for r in original if r[0] == "wh3_main_minor_cult_shallya"}
        if name in ("slot_sets", "slot_set_items", "building_levels", "building_chains"):
            extra = 3 if name=="slot_set_items" else 0
            if name=="building_levels":
                extra = 1 + sum(r[0].startswith("ulu_reflect_") for r in entries)
            if name != "building_chains":
                extra += 1  # Owner-held Slayer source
            assert len(set(r[0] for r in entries)) == len(LOCATIONS + OUTCOMES)+extra == len(entries)
    assert [s.id for s in LOCATIONS] == list(range(63732001, 63732072))
    assert [s.key for s in LOCATIONS[:6]] == ["beacon", "loaf", "exchange", "observatory", "lanterns", "muster"]
    for name, index in [("effects", 1), ("campaign_effect_scopes", 2)]:
        available = {r[0] for r in read_table(vanilla[name], name) + tables.get(name, [])}
        assert {r[index] for r in tables["building_effects_junction"]} <= available
        if name == "effects":
            names = set(re.findall(r'"(wh[a-z0-9_]+effect[a-z0-9_]+)"', mod.decode()))
            symptoms = read_table(vanilla["plague_effects"], "plague_effects")
            penalties = {k for r in symptoms for k in (r[2], r[4]) if k}
            bonuses = {k for r in symptoms for k in (r[1], r[3]) if k}
            bundles = {r[0] for r in read_table(vanilla["effect_bundles"], "effect_bundles")}
            refs = read_table(vanilla["faction_set_effect_bundles"], "faction_set_effect_bundles")
            bad = {b for b, _, k in refs if k in penalties} - {b for b, _, k in refs if k in bonuses}
            assert bad <= bundles
            assert {k for k in bad if ('["'+k+'"]=true').encode() in mod} == bad
            names -= bad
            names -= {"wh_main_effect_region_resource_", "wh3_main_effect_corruption_"}
            names.update("wh_main_effect_region_resource_"+k+"_production" for k in ("dyes","pottery","spices","furs","wine","timber","salt","iron"))
            names.update("wh3_main_effect_corruption_"+k+"_buildings_bad" for k in ("chaos","skaven","vampiric","tzeentch","slaanesh","nurgle","khorne"))
            assert names <= available, names - available
        else:
            assert {"region_to_region_own", "region_to_province_own", "region_to_force_own",
                    "force_to_force_own", "force_to_general_own", "region_to_character_enemy_text"} <= available
    # A wizard-class Horror spawns but cannot gain a rank. Its native agent
    # type must match the class used by the installed skill tree.
    agents = {(a, subtype) for a, _, subtype, _ in read_table(
        vanilla["faction_agent_permitted_subtypes"], "faction_agent_permitted_subtypes")}
    hero = re.search(rb'cm:create_agent\(s.owner,"(\w+)","(wh3_main_tze_iridescent_horror_tzeentch)"', mod)
    assert hero and tuple(field.decode() for field in hero.groups()) in agents
    assert b"getfenv(cm.get_region).ulu5" not in mod
    unit_prices = {r[14]: r[13] for r in read_table(vanilla["main_units"], "main_units")}
    from fourth_records import WYVERN, PRIZES
    custom = {*ROSTER, *DEFENDERS, "ulu_goat_echo","ulu_grn_inf_spectators", ECHOES}
    units = set(unit_prices) | custom
    assert {r[14] for r in tables["main_units"]} == custom
    assert all(r[5]==r[14] for r in tables["main_units"]) and tables["main_units"][0][44]
    assert {r[0] for r in tables["variants"]} == set(DEFENDERS) | {GOAT,GOAT+"_campaign",WITNESSES,KEEPERS,LOCKSMITH,MASQUE,ECHOES,CASKGUARD,BELLRINGERS}
    known = {r[0] for r in read_table(vanilla["unit_abilities"], "unit_abilities")}
    magic = {"ulu_"+spell for _, _, spells in DEFENDERS.values() for spell in spells}
    assert {a for a, enabled_by_effect, *_ in tables["unit_abilities"]
            if not enabled_by_effect and a in magic} == magic
    assert {a for _, a in tables[SPELLS]} == magic
    known.update(r[0] for r in tables["unit_abilities"])
    assert all(a in known and u in custom for a,u,_ in tables[ABILITIES])
    for key, (title, base, spells) in DEFENDERS.items():
        assert texts["land_units_onscreen_name_"+key] == title and base in unit_prices
        books = {group for group, unit, _ in tables[LORES] if unit == key}
        assert len(books) == int(bool(spells))
        assert {"ulu_"+name for name in spells} == {a for group,a in tables[SPELLS] if group in books}
        assert not magic.intersection(a for a,u,_ in tables[ABILITIES] if u==key)
    # Each path has four investments. A point on any branch bars all four rivals.
    assert set(tables["character_skill_nodes_skill_locks"]) == {
        (f"ulu_goat_skill_5_{a}", f"ulu_goat_node_5_{b}", 1)
        for a in range(5) for b in range(5) if a != b}
    limits = {(r[4],r[3]):r[6] for r in tables["character_skill_level_details"]}
    for col in range(5):
        for level in range(1,5):
            assert limits[f"ulu_goat_skill_5_{col}",level] == 19
    assert ("fighting_culture_daemons","melee_damage_mod_mult","ulu_refusal_damage") in tables["effect_bonus_value_battle_context_junctions"]
    assert (2,"ulu_exhaust","ulu_power_pressure",True,False,False) in tables[PHASES]
    assert ("ulu_exhaust",.5,"scalar_speed","mult") in tables["special_ability_phase_stat_effects"]
    for key, (_, _, _, price, upkeep) in ROSTER.items():
        entry=next(row for row in tables["main_units"] if row[14]==key)
        assert entry[13:16] == (price,key,upkeep)
        if key!=GOAT:
            assert entry[1]==1 and entry[32]==(key not in (LOCKSMITH,MASQUE,CASKGUARD,BELLRINGERS)) and entry[44], key
    for listener in ("witnesses", "encore"):
        subprocess.run(["lua5.1", str(ROOT / "tests" / (listener + ".lua"))],
                       input=files["script/battle/mod/ulu_" + listener + ".lua"], check=True)
    location_art = {directory + s.icon + ".png" for s in LOCATIONS
                    for directory in ("ui/buildings/icons/", "ui/eventpics/all/")}
    for name,data in seventh_files(folder):
        if name not in location_art:
            assert files.pop(name)==data
    for name, data in defender_files():
        assert files.pop(name)==data
    assert {r[7] for r in tables["land_units"]} == custom
    assert {r[2] for r in tables["unit_variants"]} == custom
    assert all(k in units and k in mod.decode() for k, _ in PRIZES.values())
    assert not any(key in mod for key in (b"ulu5", b"fifth.probe", b"ulu4", b"fourth.probe", b"loadstring", b"set_skip_faction_turn"))
    assert tables["main_units"][0][1] == 1
    assert tables["main_units"][0][13:16] == (1300, WYVERN, 325)
    assert tables["mercenary_unit_groups"][0][1:4] == (WYVERN, 1, WYVERN)
    assert tables["mercenary_pool_to_groups_junctions"][0][0:2] == (WYVERN, 0)
    assert tables["mercenary_pool_to_groups_junctions"][0][4] == "wh3_main_rogue_minor_cults"
    assert any(row[4:] == (WYVERN, "wh2_main_ror_units_all") for row in tables["unit_set_to_unit_junctions"])
    assert len([s for s in LOCATIONS if 63732031 <= s.id <= 63732040]) == 10
    from events import DILEMMAS
    choices = {k: len(DILEMMAS[k])-3 for k in ("doom", "hatch", "horses", "artillery", "patron", "pages")}
    assert choices["patron"] == 4 and sum(choices.values()) == 14
    assert {s.key: s.cost//4 for s in OUTCOMES + LOCATIONS if s.key.startswith("bell")} == {
        "bell" + (str(n) if n else ""): 1300 + 50*n for n in range(221)}
    assert len(set(s.id for s in LOCATIONS + OUTCOMES)) == len(LOCATIONS + OUTCOMES)
    factions = {r[0] for r in read_table(vanilla["factions"],"factions")}
    dip = tables["effect_bonus_value_faction_junctions"]
    assert {r[2] for r in dip} <= factions
    friends = {r[2] for r in dip if r[1] == "ulu_untainted_friends"}
    assert {"wh_main_emp_empire", "wh_main_grn_greenskins", "wh2_dlc09_tmb_khemri"} <= friends
    assert not {"wh2_main_def_cult_of_pleasure", "wh_main_vmp_vampire_counts"} & friends
    assert {x.cost // 4 for x in OUTCOMES if x.key.startswith("bell")} == set(range(1350,12301,50))
    assert all(s.id not in {t.id for t in LOCATIONS} for s in OUTCOMES)
    for unit, price in re.findall(r'key="(wh[^"]+)",name="[^"]+",rank=5,cost=(\d+)', mod.decode()):
        assert int(price) == unit_prices[unit], unit
    roster = set(re.findall(r'key="(wh[^"]+)",name="', mod.decode()))
    roster.update(re.findall(r'\{"(wh[^"]+)",[1-9]\}', mod.decode().split("local raids={")[-1].split("local function deploy")[0]))
    assert len(roster) >= 15 and roster <= units, roster-units
    assert {"region_to_force_own_regionwide_if_garrison", "region_to_force_own_provincewide",
            "region_to_faction_own"} <= available
    sealed = {r[4] for r in tables["unit_set_to_unit_junctions"] if r[5] == "ulu_raise_dead"}
    assert {"wh_main_vmp_inf_zombie", "wh2_dlc11_cst_mon_fell_bats", "wh_main_vmp_veh_black_coach"} <= sealed <= units
    assert not any("_ror" in unit for unit in sealed)
    assert ("mercenary_cost_mod", "ulu_sealed", "ulu_raise_dead") in tables["effect_bonus_value_ids_unit_sets"]
    from air_support import TRAITS, STRIKES
    payloads = {r[20] for r in read_table(vanilla["unit_special_abilities"], "unit_special_abilities")}
    assert {r[20] for r in tables["unit_special_abilities"]} <= payloads | {x[1] for x in tables["projectile_bombardments"]}
    encore = {"ulu_loec_" + k for k in ("earth","thorns","dwellers","despair","renewal","encore")}
    assert {r[0] for r in tables["army_special_abilities"]} == {"ulu_strike_"+s[0] for s in STRIKES if s[0] != "bird"} | {"ulu_seven_"+s for s in CASTS} | encore
    assert {r[0] for r in tables["unit_abilities"]} == magic | {"ulu_lock_" + k for k in ("irons", "grafts", "hold", "pens", "twisted")} | {"ulu_light_the_pyre", "ulu_passive_sanctified_silver"} | {"ulu_strike_"+s[0] for s in STRIKES} | {"ulu_seven_"+s for s in CASTS} | {"ulu_power_"+s for s in POWERS} | encore | {"ulu_loec_bound","ulu_captivating_dance","ulu_on_the_house","ulu_bellringers_drop"}
    assert {t[0] for t in tables["trait_info"]} == set(TRAITS) | {"ulu_mad_cap_taste","ulu_seniority"} | {"ulu_"+k for k in LESSONS}
    assert {r[0]: r[3] for r in tables["unit_special_abilities"] if r[0].startswith("ulu_strike_")} == {"ulu_strike_"+s[0]: s[4] for s in STRIKES}
    assert {r[0] for r in tables["trait_info"]} == {r[0] for r in tables["character_traits"]}
    assert {r[2] for r in tables["character_trait_levels"]} == {r[0] for r in tables["trait_info"]}
    check_training(tables, texts, mod, units, vanilla)
    from locations import COMMUNITIES
    assert len(COMMUNITIES) == 9 and len(PRIZES) == 21
    assert len([name for name in DILEMMAS if name.startswith("refugees_")]) == 9
    assert all(len(DILEMMAS[e]) == 5 for e in ("ladle", "names", "voice"))
    chaos = {r[2] for r in dip if r[1] == "ulu_ruinous_friends"}
    assert b'["wh3_dlc25_nur_random_plague_1_force_negative"]=true' in mod
    assert b'["wh3_dlc25_nur_random_plague_1_force_positive"]=true' not in mod
    assert tables["campaign_effect_scopes"] == [("ulu_dragnet", "provincewide", "enemy", "region", "character", "any")]
    assert b'"ulu_dragnet",-30' in mod
    assert {"wh_main_chs_chaos", "wh3_main_nur_poxmakers_of_nurgle"} <= chaos
    assert not {"wh2_main_skv_clan_mors", "wh3_dlc23_chd_zhatan", "wh_main_emp_empire"} & chaos
    check_locksmith(tables, texts, mod, ROOT)
    assert {"force_to_character_own", "character_to_force_own_alt_text", "character_to_character_own"} <= available
    for _, _, unit, level in tables["armed_citizenry_units_to_unit_groups_junctions"]:
        assert unit in units, unit
    assert {"wh_main_chs_inf_chaos_marauders_0", "wh_dlc03_bst_inf_ungor_herd_1",
            "wh2_dlc17_bst_mon_jabberslythe_0"} <= units
    subtypes = {r[0] for r in read_table(vanilla["agent_subtypes"], "agent_subtypes")}
    assert {"wh_main_vmp_vampire_death", "wh_main_vmp_wight_king", "wh_main_vmp_banshee",
            "wh2_twa04_bst_great_bray_shaman_wild", "wh2_dlc11_vmp_bloodline_blood_dragon"} <= subtypes
    assert {"wh_dlc03_bst_beastlord","wh2_dlc14_def_high_beastmaster","wh2_main_lzd_saurus_old_blood",
            "wh2_main_lzd_skink_priest_heavens"} <= subtypes
    assert {"wh_main_emp_witch_hunter", "wh_dlc07_brt_fay_enchantress", "wh_dlc07_brt_green_knight",
            "wh2_dlc14_brt_repanse", "wh_main_brt_louen_leoncouer", "wh2_dlc14_skv_master_assassin"} <= subtypes
    for trait in ("ulu_shattered", "ulu_answered", "ulu_tunnel", "ulu_inquisitor"):
        assert any(row[0] == trait for row in tables["trait_level_effects"])
    levels = read_table(vanilla["character_trait_levels"], "character_trait_levels")
    for trait, rank, points in [("wh2_main_trait_sea_legs", 1, 8), ("wh2_main_trait_wins_at_sea", 3, 9),
                                ("wh3_main_trait_corrupted_tzeentch", 1, 20)]:
        assert max((r[1], r[3]) for r in levels if r[2] == trait) == (rank, points)
    assert ("wh2_main_trait_wins_at_sea_3", 3, "wh2_main_trait_wins_at_sea", 9) in levels
    for site in LOCATIONS + OUTCOMES:
        level = "ulu_" + site.key + "_1"
        assert [r[2] for r in tables["armed_citizenry_units_to_unit_groups_junctions"] if r[3] == level] == list(site.units)
    for site in LOCATIONS:
        for path in ("buildings/icons", "eventpics/all"):
            name = "ui/" + path + "/" + site.icon + ".png"
            blob = files.pop(name)
            assert blob == (ROOT / site.art_folder / name).read_bytes() and blob.startswith(b"\x89PNG")
        assert any(row[1:3] == ("ulu_intro_" + site.key, "all/" + site.icon) for row in tables["incidents"])
    for key, value in texts.items():
        if "ulu_loaf" in key or "ulu_intro_loaf" in key:
            assert not any(spoiler in value.lower() for spoiler in ("cult", "10–20", "takeover"))
    for row in tables["dilemmas"]:
        key = row[1].removeprefix("ulu_")
        size = len(DILEMMAS[key]) - 3
        assert 2 <= size <= 4
        assert [r[0] for r in tables["cdir_events_dilemma_choice_details"] if r[1] == row[1]] == ["FIRST","SECOND","THIRD","FOURTH"][:size]
    for path, image in exchange.images().items():
        assert files.pop(path) == image and image[16:24] == (59).to_bytes(4, "big") * 2
    image = files.pop(ledger.ICON)
    assert image == (ledger.ART / ledger.ICON).read_bytes() and image[16:24] == (59).to_bytes(4, "big") * 2
    assert (ledger.KEY, ledger.ICON) in tables["ancillary_types"]
    assert [r[1] for r in tables["ancillary_to_included_agents"] if r[0] == ledger.KEY] == ["general"]
    assert {r[1:] for r in tables["ancillary_to_effects"] if r[0] == ledger.KEY} == {
        ("wh_main_effect_force_all_campaign_replenishment_rate", "character_to_force_own_alt_text", 10),
        ("wh_main_effect_force_all_campaign_recruitment_cost_all", "character_to_force_own_alt_text", -20),
        ("wh_dlc05_effect_building_global_recruitment_duration", "character_to_force_own_alt_text", -1)}
    for level, growth, corruption in (("ulu_muster_1", -30, 6), ("ulu_company_1", -10, 10)):
        defenders = ["wh_main_vmp_inf_grave_guard_0"] * 3
        if level == "ulu_company_1":
            defenders.append("wh_main_vmp_cha_wight_king_0")
        assert [r[2] for r in tables["armed_citizenry_units_to_unit_groups_junctions"] if r[3] == level] == defenders
        assert {r[1:5] for r in tables["building_effects_junction"] if r[0] == level and not r[1].startswith("ulu_tip_")} == {
            ("wh_dlc05_effect_faction_global_recruitment_points_building", "foreign_building_to_host_faction_visible", 2, 2),
            ("wh_main_effect_province_growth_building", "foreign_building_to_province", growth, growth),
            ("wh3_main_effect_corruption_vampiric_buildings_bad", "foreign_building_to_region_own_seen", corruption, corruption)}
    assert all(effect in {v[0] for v in read_table(vanilla["effects"], "effects")}
               for effect, _ in ledger.EFFECTS)
    assert len(dict(exchange.offers())) == 12
    assert all(effect in {v[0] for v in read_table(vanilla["effects"], "effects")}
               for banner in exchange.STANDARDS for effect, _ in banner.effects)
    assert b'region_effect(region, "kit"' not in mod
    assert not re.search(rb":find\([^)]*,\s*1,\s*true\)", mod)
    assert not any(bad in mod for bad in [b"loadstring", b"probe.log", b"debug.getupvalue", b"ULU_TEST"])
    assert not files, list(files)
    check_tooltips(tables, texts, vanilla, mod)
    retained = {k: read_table(archived["db/"+k+"_tables/uncapped_unusual_locations"],k)
                for k in tables.keys() | REFERENCE.keys() if "db/"+k+"_tables/uncapped_unusual_locations" in archived}
    compare_release(ROOT, retained, scripts, SCRIPT, archived[SCRIPT])
    print(f"PASS  decoded {len(tables)} tables and {len(texts)} strings, checked vanilla references", flush=True)
    run_campaign(folder / "data_script.pack", mod, "expanded", texts=texts)


if __name__ == "__main__":
    default = Path.home() / ".local/share/Steam/steamapps/common/Total War WARHAMMER III/data"
    check(Path(sys.argv[1]) if len(sys.argv)>1 else default)
