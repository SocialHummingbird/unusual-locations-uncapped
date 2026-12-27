"""Check what the building shows and compare gameplay with the released packs."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
import re

from locations import ALIGNMENT, EFFECTS, LOCATIONS, OUTCOMES, TRAINING
from records import read_table
from tooltips import EXPENSIVE, SCOPE
from events import DILEMMAS


# Earlier releases used the native chance notice even for guaranteed events.
EVENT = "wh3_main_minor_cults_chance_of_event_dummy"
# The native effect is signed. Its amount is added to each corruption type.
REDUCTION = "wh3_main_effect_corruption_reduction_buildings"
CORRECTIONS = {"ulu_pilgrims_1": 2, "ulu_chapel_1": 2, "ulu_charter_lzd_1": 8}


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
    assert automatic.keys() | choices.keys() | seven == {row[0] for row in tables["character_traits"]}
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
    main("stromfels", "blessing", "trait", "Seafarer", "Master & Commander", "province")
    main("akshina", "training", "trait", "Assassin Training", *(f"{p}%" for p in TRAINING))
    warning = main("observatory", "alignment", f"{ALIGNMENT}%", "turn", "+100 Tzeentch corruption",
                   "one turn", "susceptible Lords", "armies", "this region", "trait",
                   "Corrupted by Tzeentch", "enemies")
    assert warning.count("%") == 1 and "province" not in warning and "50" not in warning
    main("observatory", "winds", "+30", "five turns", condition="TzeentchCorruption50")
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
            assert "dilemma" in texts["effects_description_ulu_tip_" + key].lower(), (item.key, key)
    for k,v in texts.items():
        if any(x in k for x in ("ulu_loaf", "ulu_intro_loaf", "ulu_free")):
            assert not re.search(r"cult|benefactor|patron|10.{1,5}20|takeover|replaced", v, re.I), v
    for key, terms in {
        "decision_muster": ("5 turns", "defend"), "decision_workshop": ("5 turns", "artillery", "province"),
        "training": ("5%%", "20%%", "turn", "settlement"), "follow_up": ("10–20", "offer"),
        "decision_tank": ("two", "one army"), "decision_range": ("artillery", "garrison"),
        "decision_exchange": ("province", "wagon", "ruin", "empty"), "decision_coach": ("battle", "third"),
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
