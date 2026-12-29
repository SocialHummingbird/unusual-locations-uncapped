"""Check what the building shows and compare gameplay with the released packs."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
import re

from check_art import REDRAW_PACK
from locations import ALIGNMENT, ATTRITION, EFFECTS, LOCATIONS, OUTCOMES, TRAINING
from records import read_table
from tooltips import EXPENSIVE, SCOPE
from events import DILEMMAS
from exchange import STANDARDS
import check_native as native
import ledger


# Earlier releases used the native chance notice even for guaranteed events.
EVENT = "wh3_main_minor_cults_chance_of_event_dummy"
# The native effect is signed. Its amount is added to each corruption type.
REDUCTION = "wh3_main_effect_corruption_reduction_buildings"
CORRECTIONS = {"ulu_pilgrims_1": 2, "ulu_chapel_1": 2, "ulu_charter_lzd_1": 8}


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

    # Every new trait must be accounted for. A future choice may hint at a
    # trait, but its name and the alternative rewards belong in the dilemma.
    automatic = {
        "ulu_hunter": ("cairn", "hunt_prize", "Lord", "destroy"),
        "ulu_tamer": ("zoo", "escape_prize", "Lord", "destroy"),
        "ulu_bird": ("loft", "pigeon_hero", "Heroes", "province", "Pigeon Bomb"),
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
    assert automatic.keys() | choices.keys() | seven | teaching == {row[0] for row in tables["character_traits"]}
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
                assert role in row and native.LESSONS[lesson].title in row + eye, (phase, lesson)
    for trait, (place, key, *terms) in automatic.items():
        name = texts["character_trait_levels_onscreen_name_" + trait]
        main(place, key, name, "trait", *terms, condition="SkavenCorruption100" if place == "burrow" else "")
    for trait, (place, key, who) in choices.items():
        row = main(place, key, "trait", "dilemma", who)
        assert texts["character_trait_levels_onscreen_name_" + trait] not in row
    for phase in ("field1", "field2", "field3", "field4"):
        main(phase, "pyre", "Keeper of the Pyre")
    for phase in ("oath", "barrow", "chapter", "rest", "quarter", "consecrated"):
        assert not set(effects(phase)).intersection({"hunt_prize", "pyre", "decision_residence",
                                                    "decision_cask", "convoy", "voice"})
    main("caps", "decision_caps", "spellcasters", "trait", condition="ulu_surplus_four")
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
    main("akshina", "training", "trait", "Assassin Training", *(f"{p}%" for p in TRAINING))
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


def check_tooltips(tables, texts, vanilla, mod):
    items = LOCATIONS + OUTCOMES
    assert len(LOCATIONS) == 70 and len(OUTCOMES) == 302
    assert sum(x.key.startswith("bell") for x in items) == 221
    levels = {"ulu_" + x.key + "_1": x for x in items}
    copies = {r[0] for r in tables["building_levels"] if r[0].startswith("ulu_reflect_")}
    assert len(copies)>500
    assert set(levels) | copies | {"ulu_empty_reflection_1"} == {r[0] for r in tables["building_levels"]}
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
        if key in native.TIPS and "\n" in label:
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
        assert texts["building_effect_context_expressions_display_text_" + key].startswith("When ")
    rows, rosters = defaultdict(list), defaultdict(Counter)
    for level, key, scope, a, b, z, condition in tables["building_effects_junction"]:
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
    assert len(rosters)==85+len(copies), len(rosters)
    for k in copies:
        assert rosters[k] == Counter({k[len("ulu_reflect_"):-2]:1})
    assert len({x.art for x in items if x.units})==42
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
            assert intro.startswith(item.story + "\n\n") and len(intro) > len(item.story) + 20

    def effects(place):
        return {k.removeprefix("ulu_tip_"): c for k, _, _, c in rows["ulu_" + place + "_1"]}
    check_main_notices(effects, texts, tables, mod)
    for place, key, condition in [
        ("loaf", "decision_loaf", "PublicOrderGreaterThan25"), ("free", "follow_up", ""),
        ("observatory", "winds", "TzeentchCorruption50"), ("lanterns", "lit", "PublicOrderGreaterThan50"),
        ("pits", "rampage", "SkavenCorruption100"), ("caps", "decision_caps", "ulu_surplus_four"),
        ("zoo", "low", "ulu_uneasy"), ("zoo", "riot", "PublicOrderLessThan-50"),
        ("prophet", "prophecy", "ulu_prophecy"), ("cauldron", "decision_cauldron", "NurgleCorruption50"),
        ("burrow", "breach", "SkavenCorruption100"), ("crown", EXPENSIVE, ""),
    ]:
        assert effects(place)[key] == condition, place
    for place in ("company","guild","growers","squigs","retinue","remains","chapter","consecrated",
                  "barrow","order","keep","launcher","feast","hospital","strain","eyrie","roosted"):
        assert not {EVENT,"flasks","scrap","voice","favours","inquiry","eggs","challenge","prophecy","guard"}.intersection(effects(place)), place
    decisions = {entry[0] for entry in DILEMMAS.values()}
    assert len(decisions) == 35
    special = {"lanterns": {"attack"}, "crown": {"rising", "investigate"}, "dragon": {"challenge"},
               "market": {"convoy"}, "warshrine": {"voice"}, "prophet": {"prophecy"}}
    special_keys = set.union(*special.values())
    stages = {"chick": "nest", "pair": "nest", "zeal": "prophet", "frenzy": "prophet"}
    for item in items:
        prompts = {key for key in effects(item.key) if key.startswith("decision_") or key in special_keys}
        base = stages.get(item.key, item.key)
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
            elif key == "rising":
                assert line == "[[col:yellow]]2%% chance of an event each turn.[[/col]]"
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
        "decision_plaque": ("third", "technology"), "decision_arrears": ("2,000",),
        "vigil": ("defend", "grail knights", "consecrate"), "roll_call": ("next turn", "fourth"),
        "dinner": ("third", "wounded"), "pilot": ("repairs", "artillery"),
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


def compare_gameplay(root, files, scripts, script, read_text, version):
    release = json.loads((root / "workshop" / version / "release.json").read_text())
    pack = root / "dist-preview" / version / release["pack"]
    assert release["release"] == version and sha256(pack.read_bytes()).hexdigest() == release["sha256"]
    baseline = dict(scripts(pack, 3, re.compile(".*")))
    assert files.keys() == baseline.keys()

    def gameplay(lua):
        start = lua.index(b"local tooltip_keys\n")
        end = lua.index(b"-- Expanded preview.", start)
        return re.sub(rb"    tooltip_keys = \{[^\n]+\}\n", b"", lua[:start] + lua[end:])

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
