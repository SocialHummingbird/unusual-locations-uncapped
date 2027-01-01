"""Check the 71st location and recover the exact 70-location preview."""

from hashlib import sha256
import re

from build_preview import ROOT, SCRIPT, encode_pack, encode_table, encode_text
from locations import WRECK
from records import read_table
from sixth_records import GROUP, PERMISSIONS
from wreck import primary_levels

PREVIOUS = "22e4bac57f2865eaccea8aea1f9a0014b8b0c125bbef10f8847ea20f15d90da3"


def before_wreck(packed, read_text):
    old = packed.copy()
    for path in ("ui/eventpics/all/", "ui/buildings/icons/"):
        old.pop(path + WRECK.icon + ".png")
    ours = re.compile(r"ulu_(?:intro_wreck|wreck|tip_port_income|tip_pirates)|minor_cult_63732071")
    loc = "text/db/uncapped_unusual_locations.loc"
    old[loc] = encode_text({k:v for k,v in read_text(old[loc]).items() if not ours.search(k)})
    for path, blob in packed.items():
        if not path.startswith("db/") or not ours.search(blob.decode("latin1")):
            continue
        name = path[3:].split("_tables/")[0]
        old[path] = encode_table(name, [r for r in read_table(blob, name) if not ours.search(str(r))])
    # The Black Glass already authorised this mob. Restore the original order.
    path = f"db/{PERMISSIONS}_tables/uncapped_unusual_locations"
    rights = read_table(old[path], PERMISSIONS)
    row = (WRECK.units[0], GROUP)
    rights.remove(row)
    rights.insert(rights.index(("wh2_dlc11_cst_inf_zombie_gunnery_mob_1", GROUP)), row)
    old[path] = encode_table(PERMISSIONS, rights)
    lua = old[SCRIPT].decode().replace((ROOT/"preview/wreck.lua").read_text() + "\n", "")
    lua = re.sub(r'(?m)^.*(?:slots\.wreck =|register\("wreck"|batch\.listen_wreck\(|s?\.?kind == "wreck" then ).*\n', "", lua)
    old[SCRIPT] = lua.replace("wreck=true,", "").encode()
    assert sha256(encode_pack(old)).hexdigest() == PREVIOUS, "Unrelated changes to the previous 70 locations"
    return old


def check_wreck(folder, tables, labels):
    assert WRECK.units == ("wh2_dlc11_cst_inf_zombie_gunnery_mob_0",) * 2
    assert (WRECK.cost, WRECK.first_turn, WRECK.roll, WRECK.requirement) == (4000, 5, 4, "anywhere")
    row = "ulu_wreck_1"
    effects = tables["building_effects_junction"]
    assert {(e,v) for b,e,s,v,*_ in effects if b==row} == {
        ("wh_main_effect_province_growth_building",30),
        ("wh2_main_effect_region_resource_gold_idols_production",5),
        ("ulu_tip_port_income",1), ("ulu_tip_pirates",1)}
    assert labels["incidents_localised_description_ulu_intro_wreck"] == WRECK.story
    assert labels["building_short_description_texts_short_description_" + row] == WRECK.story
    assert labels["effects_description_ulu_tip_port_income"] == "[[col:green]]Income generated: 200[[/col]]"
    assert labels["effects_description_ulu_tip_pirates"] == "[[col:red]]" + WRECK.rules + "[[/col]]"
    sources = primary_levels(folder)
    assert {"wh_main_emp_settlement_minor_1", "wh_main_special_settlement_altdorf_1_emp"} <= set(sources)
    assert "wh_main_emp_port_1" not in sources
    assert [r for r in effects if r[-1]=="ulu_wreck_ashore"] == [
        (b,"wh_main_effect_economy_gdp_trade_sea","building_to_building_own",200,200,0,"ulu_wreck_ashore")
        for b in sources]
    assert ('Region.IsEffectBundleActive("ulu_wreck_harbour") == true', "ulu_wreck_ashore", True, False) in tables["building_effect_context_expressions"]
    print(f"PASS  Wreck · {len(sources)} conditional port income rows, pistol garrison, discovery and notices")
