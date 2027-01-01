"""Verify the province recruitment source and isolate the changes to location 22."""

from hashlib import sha256
import re

from build_preview import SCRIPT, ROOT, encode_pack, encode_table, encode_text
from cairn import GROUPS, SLAYERS
from records import read_table

PREVIOUS = "cc35c48037435775c7b79c9fd22779787245c1d78d2450e76c5faab02bd06dc3"
LOC = "text/db/uncapped_unusual_locations.loc"
KEYS = {"ulu_cairn_muster", "ulu_cairn_volunteers", "ulu_tip_slayer_rank"}


def before_cairn(files, scripts, read_text):
    """Recover the exact Caskguard preview to keep the earlier review checks intact."""
    def path(table):
        return f"db/{table}_tables/uncapped_unusual_locations"

    want = [LOC, SCRIPT, *(path(t) for t in ("effects", "effects_additional_tooltip_details", "building_effects_junction"))]
    archive = ROOT / "dist-preview/r2.10/uncapped_unusual_locations.pack"
    orig = dict(scripts(archive, 3, re.compile("|".join(map(re.escape, want)))))
    old = files.copy()
    old.pop(path("building_units_allowed"))
    for name in ("effects", "slot_sets", "slot_set_items", "building_levels", "building_effects_junction",
                 "effects_additional_tooltip_details", "unit_sets", "unit_set_to_unit_junctions",
                 "effect_bonus_value_ids_unit_sets", "units_to_groupings_military_permissions"):
        p = path(name)
        rows = [r for r in read_table(old[p], name) if not KEYS.intersection(r)
                and not (name == "units_to_groupings_military_permissions" and r[0] == SLAYERS and r[1] in GROUPS)]
        if p in orig:
            prior = read_table(orig[p], name)
            for key in ("ulu_progress_seats", "ulu_tip_hunt_prize", "ulu_tip_slayers"):
                if name == "building_effects_junction" and key != "ulu_tip_hunt_prize":
                    continue
                for i, row in enumerate(prior):
                    if key not in row:
                        continue
                    if key == "ulu_tip_slayers":
                        rows[next(n for n, r in enumerate(rows) if r[0] == key)] = row
                    else:
                        rows.insert(rows.index(prior[i-1])+1, row)
        old[p] = encode_table(name, rows)
    labels = {k:v for k,v in read_text(old[LOC]).items() if not any(k.endswith(s) for s in KEYS)}
    for k,v in read_text(orig[LOC]).items():
        if k.endswith(("_ulu_oath", "_ulu_cairn", "_ulu_cairn_1", "_ulu_hunter", "_ulu_tip_hunt_prize",
                       "_ulu_progress_seats", "_ulu_tip_hunt", "_ulu_tip_slayers", "_ulu_intro_cairn", "_ulu_quarry")):
            labels[k] = v
    old[LOC] = encode_text(labels)
    lua, previous = old[SCRIPT].decode(), orig[SCRIPT].decode()
    def section(s, start, stop):
        a = s.index(start)
        return s[a:s.index(stop, a)]
    lua = lua.replace((ROOT / "preview/cairn.lua").read_text().strip() + "\n\n", "")
    lua = lua.replace(section(lua, "    local barred = set(", "    conditions.gyro"),
                      '    conditions.cairn = function(r) return fought(state().slain or {}, r) end\n')
    for start, stop in [('        elseif key == "hunt"', '        elseif key == "reserve"'),
                        ('    local function history(faction,force', '    finish_hunt=function')]:
        lua = lua.replace(section(lua, start, stop), section(previous, start, stop))
    lua = lua.replace(section(lua, '        listen("BuildingDemolished",true,function(ctx)', '        listen("BuildingCompleted"'), "")
    lua = re.sub(r'(?m)^.*(?:third\.(?:migrate_losses|refresh_cairn|protect_cairn|label_cairn|alive=exists)|if key=="cairn" then return third.may_hold).*\n', '', lua)
    lua = re.sub(r'        if s.kind == "cairn" and not third.may_hold[^\n]+\n.*\n.*\n.*\n', '', lua)
    lua = lua.replace('            render()\n            if not running then', '            if not running then')
    lua = lua.replace('register("cairn", 5,', 'register("cairn", 10,')
    lua = lua.replace('slayer_rank="ulu_tip_slayer_rank"', 'slayers="ulu_tip_slayers"')
    lua = lua.replace('elseif s.kind=="cairn" then\n            third.cairn(s,r)',
                      'elseif s.kind=="cairn" and r:owning_faction():subculture()==third.dwf then\n'
                      '            region_effect(r,"contract",0,{meter("seats",third.vacancies(s))})')
    lua = lua.replace(section(lua,'        if s.kind=="cairn" then\n            third.withdraw', '        third.refresh_ui()'),
                      '        if s.kind=="cairn" and state().hunts then state().hunts.cairn=nil end\n')
    lua = lua.replace('        for k,t in pairs(d.flight or {}) do if t+recent<turn then d.flight[k]=nil end end\n',
                      section(previous,'        for _,history in ipairs({d.slain','        -- The foreign building'))
    lua = lua.replace('history(cm:get_faction(name),force,units,r,turn)','history(cm:get_faction(name),force,units,r:name(),turn)')
    lua = lua.replace('    local orders={\n','    local orders={\n        cairn={key="wh_main_dwf_inf_slayers",name="Slayers",rank=5,cost=900,cap=3},\n')
    lua = lua.replace('    -- Do not prune the saved ledger', '    orders.oath=orders.cairn\n    -- Do not prune the saved ledger')
    lua = lua.replace('        if s.kind=="brood" and f:subculture()~=third.grn then return false end',
                      '        if s.kind=="cairn" and f:subculture()~=third.dwf then return false end\n'
                      '        if s.kind=="brood" and f:subculture()~=third.grn then return false end')
    old[SCRIPT] = lua.encode()
    assert sha256(encode_pack(old)).hexdigest() == PREVIOUS, "Data outside the cairn changed"
    return old


def check_cairn(t, labels, vanilla):
    level = "ulu_cairn_muster"
    assert t["building_units_allowed"] == [(level, SLAYERS, 0, 63772222, 0, None, False)]
    assert {g for u,g in t["units_to_groupings_military_permissions"] if u == SLAYERS} == set(GROUPS) | {"wh3_main_rogue_minor_cults"}
    groups = {g for _,g in read_table(vanilla["units_to_groupings_military_permissions"], "units_to_groupings_military_permissions")}
    assert set(GROUPS) <= groups
    assert {r[4] for r in t["unit_set_to_unit_junctions"] if r[5] == level} == {SLAYERS}
    assert ("unit_xp_mod", level, level) in t["effect_bonus_value_ids_unit_sets"]
    for key,unit in [("ulu_cairn_1", SLAYERS), ("ulu_oath_1","wh2_dlc10_dwf_inf_giant_slayers")]:
        assert [r[2] for r in t["armed_citizenry_units_to_unit_groups_junctions"] if r[3]==key] == [unit]*3
    assert not [r for r in t["building_level_armed_citizenry_junctions"] if r[0] == level]
    line = "It took six oxen to shift the Ghorgon. Underneath was a single Dwarf, still holding his axe."
    assert labels["incidents_localised_description_ulu_intro_cairn"] == line
    assert labels["building_short_description_texts_short_description_ulu_cairn_1"] == line
    assert labels["building_chains_chain_tooltip_ulu_oath"] == "The Slayer’s Cairn"
    assert "Terror" in labels["incidents_localised_description_ulu_quarry"]
    assert labels["character_trait_levels_explanation_text_ulu_hunter"] == "Destroyed the Beastlord’s army and fulfilled a fallen Slayer’s oath."
