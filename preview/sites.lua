-- All mutable records use region keys, never live campaign interfaces.
local slots, catalogue, batch, third = {}, {}, {}, {conditions={}}
local fourth, fifth, sixth = {}, {}, {}
local seventh = {}
local save_key = "ulu_batch_one"
local function state()
    local data = cm:get_saved_value(save_key)
    if not data then
        data = {sites = {}, battles = {}, ogres = {}, turns = {}}
        cm:set_saved_value(save_key, data)
    end
    return data
end

local function each(list, fn)
    for i = 0, list:num_items() - 1 do fn(list:item_at(i)) end
end

local function corruption(region, kind)
    return cm:get_corruption_value_in_region(region, "wh3_main_corruption_" .. kind)
end

local imperial = {wh_main_sc_emp_empire = true, wh_main_sc_brt_bretonnia = true, wh3_main_sc_ksl_kislev = true}
local allowed = {crown = imperial, stromfels = {
    wh_main_sc_emp_empire = true, wh_main_sc_brt_bretonnia = true, wh3_main_sc_ksl_kislev = true,
    wh_dlc08_sc_nor_norsca = true, wh2_dlc11_sc_cst_vampire_coast = true
}}
local function heartlands(region)
    return region:is_contained_in_region_group("cai_region_hint_area_empire")
        or region:is_contained_in_region_group("cai_region_hint_area_bretonnia")
        or region:is_contained_in_region_group("cai_region_hint_area_kislev")
end
local function old_port(region)
    if not region:settlement():is_port() then return false end
    local p = region:province_name()
    return p == "wh3_main_combi_province_the_wasteland" or p == "wh3_main_combi_province_tilea"
        or p == "wh3_main_combi_province_estalia" or heartlands(region)
end
local function fought(history, region)
    local when = history[region:name()]
    return when and cm:turn_number() - when <= recent
end

local function incident(region, event)
    cm:trigger_incident_with_targets(region:owning_faction():command_queue_index(),
        "ulu_" .. event, 0, 0, 0, 0, region:cqi(), 0)
end

local function region_effect(region, key, duration, effects)
    local bundle = cm:create_new_custom_effect_bundle("ulu_" .. key)
    bundle:set_duration(duration)
    for _, row in ipairs(effects) do bundle:add_effect(row[1], row[2], row[3]) end
    cm:apply_custom_effect_bundle_to_region(bundle, region)
end

local function force_effect(lord, key, duration, effects)
    local bundle = cm:create_new_custom_effect_bundle("ulu_" .. key)
    bundle:set_duration(duration)
    for _, row in ipairs(effects) do bundle:add_effect(row[1], row[3] or "force_to_force_own", row[2]) end
    cm:apply_custom_effect_bundle_to_force(bundle, lord:military_force())
end

local counters = {exchange = "wagons", coach = "flasks", scrap = "chance"}
local function progress(s, region)
    local label = counters[s.phase]
    if not label then return end
    local effects = {{"ulu_progress_" .. label, "region_to_region_own", s.count}}
    region_effect(region, label, 0, effects)
end

local function harbour(region)
    -- Ask for a sea tile at this port, not every sea touching the region's land boundary.
    for _, radius in ipairs({3, 6, 9, 12}) do
        local x, y = cm:find_valid_spawn_location_for_character_from_settlement(
            region:owning_faction():name(), region:name(), true, false, radius)
        if x and x > 0 then
            local d = cm:model():world():region_data_at_position(x, y)
            if not d:is_null_interface() and d:is_sea() then return d:key() end
        end
    end
end

local refresh_province
local function start(kind, region, marker)
    local key = region:name()
    local s = {key = key, kind = kind, phase = kind, owner = region:owning_faction():name(),
        started = cm:turn_number(), count = kind == "scrap" and 2 or 0, marker = marker or "mc_ulu_" .. kind}
    state().sites[key] = s
    if kind == "beacon" then s.sea = harbour(region) end
    progress(s, region)
    batch.start(s, region)
    third.start(s, region)
    fourth.sync(s, region, true)
    fifth.start(s, region)
    sixth.start(s, region)
    seventh.start(s, region)
    if kind == "wreck" then batch.harbour(region) end
    batch.train_here(s, region)
    if kind == "crown" or kind == "exchange" then refresh_province(region) end
    return s
end

local function site_building(region)
    local manager = region:foreign_slot_manager_for_faction(owner)
    if manager:is_null_interface() then return end
    local list = manager:slots()
    if list:num_items() == 0 then return end
    local slot = list:item_at(0)
    if slot:has_building() then return slot:building() end
end

local function active(s)
    local region = cm:get_region(s.key)
    if region and not region:is_null_interface() and not region:is_abandoned()
        and region:owning_faction():name() == s.owner and state().sites[s.key] == s
        and MINOR_CULT_REGIONS[s.key] == s.marker
        and (s.phase == "breach" and vacant(s.key) or site_building(region) == "ulu_" .. s.phase .. "_1") then
        return region
    end
end

local function cleanup(s)
    if s.kind == "wreck" then batch.lose_harbour(s.key) end
    batch.stop_training(s)
    local label = counters[s.phase]
    if label then cm:remove_effect_bundle_from_region("ulu_" .. label, s.key) end
    if s.arrears then
        cm:remove_effect_bundle_from_region("ulu_arrears", s.key)
        s.arrears = nil
    end
end

local function apply_arrears(s, region)
    if s.phase ~= "muster" or not s.arrears then return end
    local effects = {{"wh_main_effect_public_order_base", "region_to_province_own", -5}}
    if s.arrears == 2 then
        effects[2] = {"wh3_main_effect_corruption_vampiric_buildings_bad", "region_to_region_own", 10}
    end
    region_effect(region, "arrears", 0, effects)
end

local changing = {}
local garrisons = {muster=true, company=true, launcher=true, coach=true, retinue=true, remains=true, crown=true,
    cask=true, rest=true, cairn=true, oath=true, zoo=true, regulars=true, tollhouse=true,
    embassy=true, guardians=true, awake=true, pits=true, caps=true, growers=true, squigs=true, garden=true, crypt=true, sotek=true, sotek2=true,
    sotek3=true, sotek4=true, keep=true, dancers=true}

-- The UI deletes the manager before the removal listener runs. WH3 still
-- includes its units in armed_citizenry_army() until a building changes.
-- Use the shrine's empty garrison and zero passive effects to force one
-- recount. No reveal, registration, incident, reward or discovery roll.
local function recount(key, refresh_income)
    local region = cm:get_region(key)
    if not region or region:is_null_interface() or region:is_abandoned()
        or MINOR_CULT_REGIONS[key] or not vacant(key) then return end
    local cqi = cm:get_faction(owner):command_queue_index()
    cm:add_foreign_slot_set_to_region_for_faction(cqi, region:cqi(), slots.stromfels)
    if site_building(region) == "ulu_stromfels_1" then
        -- Removing the Prophet through the UI also leaves the old GDP cached.
        -- Reapply this empty building once so the collection ends immediately.
        if refresh_income then
            local slot = region:foreign_slot_manager_for_faction(owner):slots():item_at(0)
            cm:foreign_slot_instantly_upgrade_building(slot, "ulu_stromfels_1")
        end
        cm:remove_faction_foreign_slots_from_region(cqi, region:cqi())
    end
end

local function forget(s)
    if state().sites[s.key] ~= s then return end
    cleanup(s)
    state().sites[s.key] = nil
    batch.remove(s)
    if s.kind == "dancers" then dance.remove(s) end
    third.remove(s)
    fourth.remove(s)
    fifth.remove(s)
    sixth.remove(s)
    seventh.remove(s)
    if MINOR_CULT_REGIONS[s.key] == s.marker then MINOR_CULT_REGIONS[s.key] = nil end
    local data = catalogue[s.kind].saved_data
    if data.region_key == s.key then retire(data) end
    if (garrisons[s.phase] or fourth.garrisons[s.kind] or sixth.guards[s.phase]) and not changing[s.key] and vacant(s.key) then
        cm:callback(function() recount(s.key, s.kind == "prophet") end, 0.1)
    end
    if s.kind == "crown" or s.kind == "exchange" or s.phase == "company" then
        refresh_province(cm:get_region(s.key))
    end
end

local function remove(region)
    -- Removing the manager alone leaves WH3's cached garrison intact.
    -- Dismantling its building first makes the engine recount the defenders.
    local manager = region:foreign_slot_manager_for_faction(owner)
    if manager:is_null_interface() then return false end
    local list = manager:slots()
    -- Remove the Black Glass reflections before its parent. Removing just
    -- the foreign manager leaves its extra units in the settlement army.
    for i=list:num_items()-1,0,-1 do
        local slot=list:item_at(i)
        if slot:has_building() then cm:foreign_slot_instantly_dismantle_building(slot) end
    end
    if vacant(region:name()) then return true end
    cm:remove_faction_foreign_slots_from_region(cm:get_faction(owner):command_queue_index(), region:cqi())
    return vacant(region:name())
end

local function close(s)
    local region = active(s)
    if not region then return false end
    changing[s.key] = true
    local ok = s.phase == "breach" or remove(region)
    if ok then forget(s) end
    changing[s.key] = nil
    return ok
end

local function put(region, phase)
    if not vacant(region:name()) then return false end
    cm:add_foreign_slot_set_to_region_for_faction(cm:get_faction(owner):command_queue_index(),
        region:cqi(), slots[phase])
    if site_building(region) ~= "ulu_" .. phase .. "_1" then return false end
    cm:foreign_slot_set_reveal_to_faction(region:owning_faction(), region:foreign_slot_manager_for_faction(owner))
    return true
end

-- Keep the original saved_data identity across a change of building. A
-- scripted removal can dispatch the vanilla removal callback synchronously.
local function transform(s, phase)
    local region = active(s)
    if not region then return false end
    changing[s.key] = true
    -- The tower has fallen. Reserve the site through the defence without
    -- leaving a building the player could still pay to demolish.
    local ok = (s.phase == "breach" or remove(region)) and (phase == "breach" or put(region, phase))
    if ok then
        cleanup(s)
        -- The base pack retires an empty slot when its marker equals the
        -- catalogue key. A pending defence still owns this reservation.
        if phase == "breach" then s.marker = "mc_ulu_bell_defence"
        elseif s.phase == "breach" then s.marker = "mc_ulu_bell" end
        s.phase = phase
        batch.train_here(s, region)
    elseif s.phase ~= "breach" and vacant(s.key) then
        put(region, s.phase)
    end
    changing[s.key] = nil
    local data = catalogue[s.kind].saved_data
    data.status, data.region_key = 1, s.key
    MINOR_CULT_REGIONS[s.key] = s.marker
    return ok
end

-- Process multiple camps deterministically, even if a choice moves a camp.
local function visit(fn)
    local sites, keys = state().sites, {}
    for key in pairs(sites) do keys[#keys + 1] = key end
    table.sort(keys)
    for _, key in ipairs(keys) do
        local s = sites[key]
        if s and not changing[key] then
            local region = active(s)
            if region then fn(s, region) else forget(s) end
        end
    end
end
