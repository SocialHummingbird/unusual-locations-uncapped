"""Compare the decoded pack with the r2 gameplay rules and the public r2.2 build."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
import re

from locations import EFFECTS, LOCATIONS, OUTCOMES
from records import read_table
from tooltips import EXPENSIVE, SCOPE, UNITS
from events import DILEMMAS


# Earlier releases used the native chance notice even for guaranteed events.
EVENT = "wh3_main_minor_cults_chance_of_event_dummy"
# The native effect is signed. Its amount is added to each corruption type.
REDUCTION = "wh3_main_effect_corruption_reduction_buildings"
CORRECTIONS = {"ulu_pilgrims_1": 2, "ulu_chapel_1": 2, "ulu_charter_lzd_1": 8}


def check_tooltips(tables, texts, vanilla, mod):
    items = LOCATIONS + OUTCOMES
    assert len(LOCATIONS) == 47 and len(OUTCOMES) == 277
    assert sum(x.key.startswith("bell") for x in items) == 221
    levels = {"ulu_" + x.key + "_1": x for x in items}
    assert set(levels) == {r[0] for r in tables["building_levels"]}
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
    assert set(UNITS) == {u for counts in rosters.values() for u in counts}
    for level, item in levels.items():
        description = texts["building_short_description_texts_short_description_" + level]
        assert description != item.rules and "[[" not in description and len(description) < 260
        assert rosters[level] == Counter(item.units)
        entries = rows[level]
        assert len(entries) == len({(k, c) for k, _, _, c in entries}), level
        mechanical = [(k, sc, n, c) for k, sc, n, c in entries if k not in display and k not in (EVENT, EXPENSIVE)]
        assert mechanical == [(*EFFECTS[k], n, condition[0] if condition else "") for k, n, *condition in item.effects]
        if item.units:
            name = "ulu_tip_" + item.key + "_guard"
            assert (name, SCOPE, 1, "") in entries
            roster = ", ".join(f"{n} × {UNITS[u]}" for u, n in Counter(item.units).items())
            assert roster in texts["effects_description_" + name]
        if item.key.startswith("bell"):
            assert ("ulu_tip_cost_" + str(item.cost), SCOPE, 1, "") in entries
            assert f"{item.cost//4:,} gold" in texts["effects_description_ulu_tip_cost_" + str(item.cost)]
        if item in LOCATIONS:
            intro = texts["incidents_localised_description_ulu_intro_" + item.key]
            assert intro.startswith(item.story + "\n\n") and len(intro) > len(item.story) + 20

    def effects(place):
        return {k.removeprefix("ulu_tip_"): c for k, _, _, c in rows["ulu_" + place + "_1"]}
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
    assert len(decisions) == 22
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
        "decision_exchange": ("province", "ruin"), "decision_coach": ("battle", "third"),
        "decision_plaque": ("third", "technology"), "decision_arrears": ("2,000",),
        "vigil": ("defend", "grail knights", "consecrate"), "roll_call": ("next turn", "fourth"),
        "dinner": ("third", "wounded"), "pilot": ("repairs", "artillery"),
    }.items():
        label = texts["effects_description_ulu_tip_" + key].lower()
        assert all(term in label for term in terms), (key, label)
    assert "10–20" not in texts["incidents_localised_description_ulu_intro_loaf"]
    assert not re.search(r"cult|benefactor|takeover", texts["effects_description_ulu_tip_follow_up"], re.I)
    assert all(("follow_up" in effects(x.key)) == (x.key == "free") for x in items)
    print("PASS  22 dilemma locations, automatic events, spent triggers, deadlines and retained bakery secrecy")
    for level, amount in CORRECTIONS.items():
        reduction = [row for row in rows[level] if row[0] == REDUCTION]
        assert reduction == [(REDUCTION, "foreign_building_to_region_own_seen", -amount, "")], (level, reduction)
    for key in ("campaign_payload_ui_details_description_", "cdir_events_dilemma_choice_details_localised_choice_title_"):
        assert "+8 Untainted" in texts[key + "ulu_refugees_lzdSECOND"]
    print("PASS  Encampment and Chapel reduce local corruption by 2, Lizardmen Quarter by 8")
    print(f"PASS  {len(levels)} tooltips, {len(display)} display effects, {len(details)} secondary details, {len(UNITS)} defender types")


def compare_r22(root, files, scripts, script, read_text):
    release = json.loads((root / "workshop/r2.2/release.json").read_text())
    pack = root / "dist-preview/r2.2" / release["pack"]
    assert release["release"] == "r2.2" and sha256(pack.read_bytes()).hexdigest() == release["sha256"]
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
    print("PASS  r2.2 gameplay Lua, gameplay tables, art, dilemmas and saves retain the same definitions")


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
    renderer = (root / "preview/tooltips.lua").read_text().encode() + b"\n"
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
