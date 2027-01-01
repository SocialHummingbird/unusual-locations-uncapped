"""Location 21. Packed Caskguard records, costume and exact earlier preview."""

import json
import re
from hashlib import sha256
from struct import unpack_from
from xml.etree import ElementTree

from build_preview import SCRIPT, encode_pack, encode_table, encode_text
from caskguard import ART, BASE, BREW, CASKGUARD, ROUND, files
from caskguard_models import DEFS, FOLDER
from check_art import pixels
from records import read_table
from seventh_records import f32
from sixth_records import ABILITIES, PHASES

PREVIOUS = "83777478407e7162ac0519476e0f7efd9250c5685bebd87dfa67aaa85644e188"
ADDITION = re.compile(r"ulu_(?:dwf_inf_caskguard|caskguard|on_the_house)")


def before_regiment(packed, original, text):
    """Recover the exact 200-gold preview, including its old local hiring UI."""
    old = packed.copy()
    for path, blob in files():
        assert old.pop(path) == blob, path
    for path, blob in packed.items():
        if not path.startswith("db/"):
            continue
        name = path[3:].split("_tables/")[0]
        rows = []
        for row in read_table(blob, name):
            if ADDITION.search(str(row)):
                continue
            if name in ("effects", "effects_additional_tooltip_details") and row[0] == "ulu_tip_rangers":
                row = tuple(v.replace("unit_capacity.png", "army.png") if isinstance(v, str) else v for v in row)
            rows.append(row)
        old[path] = encode_table(name, rows)
    labels = {k: v for k, v in text.items() if not ADDITION.search(k)}
    for key in (
        "effects_description_ulu_tip_rangers",
        "effects_additional_tooltip_details_localised_description_ulu_tip_rangers",
        "campaign_payload_ui_details_description_ulu_caskSECOND",
        "cdir_events_dilemma_choice_details_localised_choice_title_ulu_caskSECOND",
        "character_trait_levels_explanation_text_ulu_toast",
    ):
        labels[key] = original[key]
    old["text/db/uncapped_unusual_locations.loc"] = encode_text(labels)
    lua = packed[SCRIPT].decode()
    lua = lua.replace('    third.caskguard = "ulu_dwf_inf_caskguard"\n', "")
    lua = lua.replace('["ulu_dwf_inf_caskguard"]=true,', "")
    lua = lua.replace("-- Location-specific regiments", "-- Both location-specific regiments")
    lua = re.sub(r"(?s)    -- The inn supplies recruitment rights\..*?(?=    function third.sync\()", "", lua)
    lua = lua.replace('        if s.phase == "rest" then caskguard(s, false) end\n', "")
    lua = lua.replace(
        'elseif s.phase=="rest" then\n            caskguard(s, true)\n        elseif s.kind=="cairn"',
        'elseif s.phase=="rest" or s.kind=="cairn"',
    )
    lua = lua.replace(
        "    local orders={\n",
        "    local orders={\n"
        '        rest={key="wh_dlc06_dwf_inf_bugmans_rangers_0",name="Bugman’s Rangers",rank=5,cost=800,cap=2},\n',
        1,
    )
    old[SCRIPT] = lua.encode()
    assert sha256(encode_pack(old)).hexdigest() == PREVIOUS, "Data outside the Caskguard changed"
    return old


def check_caskguard(t, texts, vanilla, packed):
    def find(table, key=CASKGUARD, idx=0, base=False):
        rows = read_table(vanilla[table], table) if base else t[table]
        (match,) = [r for r in rows if r[idx] == key]
        return match

    main = find("main_units", idx=14)
    assert main[1] == 1 and main[13:16] == (1000, CASKGUARD, 250) and not main[32] and main[44]
    assert (CASKGUARD, "wh_main_group_dwarfs") in t["units_to_groupings_military_permissions"]
    assert find("mercenary_unit_groups", idx=1) == (100.0, CASKGUARD, 1, CASKGUARD, True, f32(0.1), 0)
    assert find("mercenary_pool_to_groups_junctions")[3:5] == (
        "wh_dlc04_emp_units_of_renown_pool",
        "wh3_main_rogue_minor_cults",
    )
    assert (1, CASKGUARD, None) in t["campaign_mercenary_unit_character_level_restrictions"]
    assert ("mercenary_unit_xp_mod", "ulu_caskguard_rank", CASKGUARD) in t["effect_bonus_value_ids_unit_sets"]
    assert {r[4] for r in t["unit_set_to_unit_junctions"] if r[5] == CASKGUARD} == {CASKGUARD}
    assert not any(r[2] == CASKGUARD for r in t["armed_citizenry_units_to_unit_groups_junctions"])
    original = find("land_units", BASE, 7, True)
    land = find("land_units", idx=7)
    assert {i for i, (v, w) in enumerate(zip(original, land, strict=True)) if v != w} == {6, 7, 11, 12, 20, 38}
    assert original[10:13] == (24, 38, 75) and original[38] == 20
    assert land[10:13] == (24, 44, 85) and land[38] == 16
    assert {r[0] for r in t[ABILITIES] if r[1] == CASKGUARD} == {BREW, ROUND}
    assert [r[1] for r in t[ABILITIES] if r[0] == ROUND] == [CASKGUARD]
    spec = find("unit_special_abilities", ROUND)
    assert spec[1:10] == (20.0, 90.0, 2, 0.0, False, 1, 0, False, 0.0)
    assert spec[11:19] == (True, False, False, 35.0, False, True, 0.0, False)
    assert spec[23] == 0 and not spec[44] and not spec[57]
    assert find("unit_abilities", ROUND)[9] == "active"
    # Elfish Healing Herbs uses the same single ally / no self rules.
    herbs = "wh3_dlc27_unit_abilities_elfish_healing_herbs"
    recipients = find(PHASES, herbs, 2, True)[3:]
    assert recipients == (False, True, False)
    assert find(PHASES, ROUND, 2) == (1, ROUND, ROUND, *recipients)
    phase = find("special_ability_phases", ROUND, 2)
    assert phase[0] == 20 and phase[9] == 1 and not phase[12] and phase[27] == f32(0.004)
    assert (ROUND, 0.75, "scalar_speed", "mult") in t["special_ability_phase_stat_effects"]
    assert ("unbreakable", ROUND, "positive") in t["special_ability_phase_attribute_effects"]
    assert {flag for flag, k in t["special_ability_to_invalid_target_flags"] if k == ROUND} == {
        "unit_is_large",
        "unit_is_commander_class",
        "unit_is_artillery_or_war_machine",
    }
    assert texts["unit_abilities_onscreen_name_" + ROUND] == "On the House!"
    explanation = texts["character_trait_levels_explanation_text_ulu_toast"]
    assert "Bugman’s XXXXXX" in explanation and explanation != texts["character_trait_levels_colour_text_ulu_toast"]
    assert "rank 9" in texts["campaign_payload_ui_details_description_ulu_caskSECOND"]
    assert "Caskguard" in texts["effects_description_ulu_tip_rangers"]
    assert all(
        "Caskguard" not in texts[k]
        for k in (
            "incidents_localised_description_ulu_intro_cask",
            "effects_description_ulu_tip_decision_cask",
            "building_chains_encyclopedia_description_ulu_cask",
        )
    )
    assert find("unit_variants", idx=2)[3:] == (CASKGUARD, CASKGUARD)
    colour = find("unit_variants_colours", idx=12)
    assert colour[0] is None and colour[13] is None and colour[7] == "soldier"
    for rec in json.loads((ART / "requests.json").read_text()):
        content = packed[rec["export"]]
        assert sha256(content).hexdigest() == rec["export_sha256"]
        assert len(rec["inputs"]) == 3 and rec["prompt"]
        assert sha256((ART / rec["master"]).read_bytes()).hexdigest() == rec["master_sha256"]
        assert not {rec["export_sha256"], rec["master_sha256"]} & {r["sha256"] for r in rec["inputs"]}
        card = rec["id"] == "caskguard"
        alpha = pixels(content, *((60, 130) if card else (59, 59)))[3::4]
        assert (min(alpha), max(alpha)) == ((255, 255) if card else (0, 255))
    vmd = ElementTree.fromstring(packed[DEFS + CASKGUARD + ".variantmeshdefinition"])
    slots = {x.get("name"): x for x in vmd}
    assert slots["shield"].get("attach_point") == "be_prop_2"
    assert len(slots["head"]) == 2 and len(slots["cape"]) == 2 and len(slots["ornament"]) == 1
    for path, data in files():
        if path.endswith((".wsmodel", ".xml.material", ".variantmeshdefinition")):
            for node in ElementTree.fromstring(data).iter():
                ref = node.get("model") or node.text or ""
                if ref.startswith("variantmeshes/wh_variantmodels/ulu/"):
                    assert ref in packed, ref
    for name, material, stride in (("ale", 65, 36), ("shield", 68, 32)):
        blob = packed[FOLDER + name + ".rigid_model_v2"]
        assert blob[:4] == b"RMV2" and unpack_from("<II", blob, 4) == (8, 1)
        fmt, size, start, n, stop, count = unpack_from("<6I", blob, 168)
        assert fmt == material and size + 168 == len(blob) and stop - start == stride * n
        assert count % 3 == 0 and max(unpack_from(f"<{count}H", blob, 168 + stop)) < n
    print("PASS  Caskguard roster, rank, native healing, target filters, colours, equipment and artwork")
