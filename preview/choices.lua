-- A takeover draws from unused, enabled vanilla cults. Mirror their placement
-- restrictions here without running CA's world search or a second chance roll.
local cults = {
    mc_purple_hand = true, mc_cult_of_painted_skin = true, mc_cult_of_possessed = true,
    mc_cult_of_exquisite_cadaver = true, mc_cult_of_yellow_fang = true
}
local function takeover(s, region)
    local options = {}
    for i, entry in ipairs(MINOR_CULT_LIST) do
        local c = entry.cult
        if cults[entry.key] and c.saved_data.status == 0 and cm:turn_number() >= c.valid_from_turn
            and c.valid_subcultures[region:owning_faction():subculture()]
            and (not c.force_region or c.force_region == s.key)
            and (not c.valid_provinces or c.valid_provinces[region:province_name()])
            and (entry.key ~= "mc_cult_of_yellow_fang" or corruption(region, "skaven") <= 50) then
            options[#options + 1] = i
        end
    end
    if #options == 0 then
        if close(s) then incident(region, "retire") end
        return
    end
    local index = options[cm:random_number(#options)]
    changing[s.key] = true
    if remove(region) then
        MINOR_CULT_REGIONS[s.key] = nil
        if spawn_minor_cult(s.key, index) and not vacant(s.key) then
            forget(s)
        else
            put(region, s.phase)
            MINOR_CULT_REGIONS[s.key] = s.marker
            catalogue.loaf.saved_data.status = 1
        end
    end
    changing[s.key] = nil
end

local function destination_ok(s, region)
    return region and not region:is_null_interface() and region:name() ~= s.key
        and not region:is_abandoned() and region:owning_faction():name() == s.owner
        and not MINOR_CULT_REGIONS[region:name()] and vacant(region:name())
        and catalogue.crown.condition(region)
end

local function destination(s, faction)
    local options = {}
    each(faction:region_list(), function(region)
        if destination_ok(s, region) then options[#options + 1] = region:name() end
    end)
    if #options > 0 then return options[cm:random_number(#options)] end
end

local function extend(s, region, spread)
    local target = s.destination and cm:get_region(s.destination)
    if not destination_ok(s, target) or not put(target, "crown") then return false end
    -- Reserve the destination before touching the old camp or its buildings.
    if not spread and not close(s) then remove(target) return false end
    local key = target:name()
    MINOR_CULT_REGIONS[key] = "mc_ulu_crown_extra"
    local child = start("crown", target, "mc_ulu_crown_extra")
    if spread then
        s.spent = true
        each(region:slot_list(), function(slot)
            if slot:has_building() then
                local b = slot:building()
                cm:instant_set_building_health_percent(s.key, b:name(), math.max(1, b:percent_health() - damage))
            end
        end)
    else
        child.spent = s.spent
    end
    incident(target, "intro_crown")
    return true
end

-- Direct attacks issued outside the AI's turn can be lost. Reissue the
-- settlement order on the next host turn if the army still has the same Lord.
local function order_attack(host, raid)
    local lord = cm:get_character_by_cqi(raid.leader)
    local target = cm:get_region(raid.target)
    if not lord or lord:is_null_interface() or not lord:has_military_force()
        or lord:military_force():command_queue_index() ~= raid.force or lord:faction():name() ~= host:name()
        or target:is_abandoned() or target:owning_faction():name() ~= raid.enemy
        or not host:at_war_with(target:owning_faction()) or lord:is_besieging() then return end
    local lookup = cm:char_lookup_str(lord)
    cm:enable_movement_for_character(lookup)
    cm:replenish_action_points(lookup)
    cm:attack_region(lookup, raid.target, true)
end

local function attack(s, region)
    local host
    for _, key in ipairs({"wh2_dlc13_bst_beastmen_invasion", "wh_dlc03_bst_beastmen_chaos",
                          "wh2_dlc17_bst_beastmen_qb4", "wh2_dlc17_bst_beastmen_qb5"}) do
        local f = cm:get_faction(key)
        if f and not f:is_null_interface() and f:is_dead() then host = f break end
    end
    if not host then return false end
    local x, y = cm:find_valid_spawn_location_for_character_from_settlement(host:name(), s.key, false, true, 7)
    if not x or x < 0 then return false end
    local units = {"wh2_dlc17_bst_mon_jabberslythe_0"}
    for i = 1, pairs_of_units do
        units[#units + 1] = "wh_main_chs_inf_chaos_marauders_0"
        units[#units + 1] = "wh_dlc03_bst_inf_ungor_herd_1"
    end
    cm:create_force_with_general(host:name(), table.concat(units, ","), s.key, x, y, "general",
        "wh2_twa04_bst_great_bray_shaman_wild", "", "", "", "", true, function(cqi)
            local leader = cm:get_character_by_cqi(cqi)
            if not leader or not leader:has_military_force() or not active(s) then return end
            if not host:at_war_with(region:owning_faction()) then
                cm:force_declare_war(host:name(), s.owner, false, false)
            end
            if host:at_war_with(region:owning_faction()) and close(s) then
                local raid = {leader = cqi, force = leader:military_force():command_queue_index(),
                              target = s.key, enemy = s.owner}
                local data = state()
                data.raids = data.raids or {}
                data.raids[host:name()] = raid
                order_attack(host, raid)
            else
                cm:kill_character(cm:char_lookup_str(leader), true, true)
            end
        end, true)
    return true
end

local heroes = {{"wizard", "wh_main_vmp_vampire_death"}, {"champion", "wh_main_vmp_wight_king"},
                {"spy", "wh_main_vmp_banshee"}}
local function companions(s)
    s.paid = s.paid or 0
    for i = s.paid + 1, #heroes do
        local x, y = cm:find_valid_spawn_location_for_character_from_settlement(s.owner, s.key, false, true, 9)
        if not x or x < 0 then return end
        local hero = cm:create_agent(s.owner, heroes[i][1], heroes[i][2], x, y, true)
        if not hero or hero:is_null_interface() then return end
        s.paid = i
    end
end

local function challenge(s, region)
    if s.host then return true end
    local host
    for _, name in ipairs({"wh3_dlc26_vmp_templehof_qb", "wh_main_vmp_vampire_counts_qb2",
                          "wh_main_vmp_vampire_counts_qb3", "wh_main_vmp_vampire_counts_qb1",
                          "wh3_dlc25_vmp_vampire_counts_invasion"}) do
        local f = cm:get_faction(name)
        if f and not f:is_null_interface() and f:is_dead() then host = f break end
    end
    if not host then return false end
    local x, y = cm:find_valid_spawn_location_for_character_from_settlement(host:name(), s.key, false, true, 7)
    if not x or x < 0 then return false end
    local units = {"wh_dlc02_vmp_cav_blood_knights_0", "wh_main_vmp_cav_black_knights_0",
        "wh_main_vmp_cav_black_knights_0", "wh_main_vmp_inf_grave_guard_0", "wh_main_vmp_inf_grave_guard_0",
        "wh_main_vmp_inf_skeleton_warriors_0", "wh_main_vmp_inf_skeleton_warriors_0"}
    s.host = host:name()
    cm:create_force_with_general(s.host, table.concat(units, ","), s.key, x, y, "general",
        "wh2_dlc11_vmp_bloodline_blood_dragon", "", "", "", "", true, function(cqi)
            local lord = cm:get_character_by_cqi(cqi)
            if not lord or not lord:has_military_force() then s.host = nil return end
            if active(s) and not host:at_war_with(region:owning_faction()) then
                cm:force_declare_war(s.host, s.owner, false, false)
            end
            if active(s) and host:at_war_with(region:owning_faction()) then
                s.force = lord:military_force():command_queue_index()
            else
                cm:kill_character(cm:char_lookup_str(lord), true, true)
                s.host = nil
            end
        end, true)
    return true
end

-- The remaining digits are both the visible button order and the save data.
-- Including them in the dilemma key makes a duplicate click from the
-- preceding menu harmless, even when that button now names a different item.
local function exchange_menu(s)
    return "exchange_" .. s.count .. "_" .. (s.standards or "123")
end

local offer
local function trade(s, region, choice, key)
    local remaining = s.standards or "123"
    local legacy = key == "ulu_exchange_" .. s.count and not s.standards
    if s.count < 1 or s.count > #remaining then return false end
    if not legacy and key ~= "ulu_" .. exchange_menu(s) then return false end
    if choice == (legacy and 0 or #remaining) then
        if not close(s) then return false end
        cm:treasury_mod(s.owner, s.count * batch.wagon_price)
        return true
    end
    if legacy then
        if choice ~= 1 then return false end
    else
        local index = choice + 1
        if index < 1 or index > #remaining then return false end
        local item = batch.standards[tonumber(remaining:sub(index, index))]
        local faction = region:owning_faction()
        if not item or (s.count == 1 and not close(s)) then return false end
        s.standards = remaining:sub(1, index - 1) .. remaining:sub(index + 1)
        s.count = s.count - 1
        cm:add_ancillary_to_faction(faction, item, true)
        if s.count == 0 then return true end
        progress(s, region)
    end
    -- Keep the site locked against extra victories until the menu closes.
    -- Wait for the old panel to be dismissed before opening its successor.
    s.request = "exchange"
    cm:callback(function()
        local home = active(s)
        if home and s.request == "exchange" then offer(s, home, "exchange") end
    end, 0.2)
    return true
end

local function resolve(s, region, event, choice, key)
    local first, faction = choice == 0, region:owning_faction()
    if sixth.choices[event] then return sixth.choose(s,region,event,choice) end
    if seventh.choices[event] then return seventh.choose(s,region,event,choice) end
    if fifth.choices[event] or fifth.refugee_choice(event) then return fifth.choose(s,region,event,choice) end
    if fourth.choices[event] then return fourth.choose(s,region,event,choice) end
    if third.choices[event] then return third.choices[event](s, region, first) end
    if event == "caps" then
        if not transform(s, first and "growers" or "squigs") then return false end
        batch.sync(s, region)
    elseif event == "workshop" then
        if not first then return close(s) end
        if faction:treasury() < endowment or not transform(s, "guild") then return false end
        cm:treasury_mod(s.owner, -endowment)
    elseif event == "dragon" then
        if first then return challenge(s, region) end
        if faction:treasury() < tithe or not close(s) then return false end
        cm:treasury_mod(s.owner, -tithe)
    elseif event == "loaf" then
        if first then return close(s) end
        if not transform(s, "free") then return false end
        s.due = cm:turn_number() + cm:random_number(20, 10)
    elseif event == "exchange" then
        return trade(s, region, choice, key)
    elseif event == "lanterns" then
        s.decided = true
        if first then
            s.dark_until = cm:turn_number() + 2
            region_effect(region, "dark", 2, {{ambush, "region_to_force_own", 50}})
            each(faction:military_force_list(), function(force)
                if force:has_effect_bundle("ulu_road") then
                    cm:remove_effect_bundle_from_force("ulu_road", force:command_queue_index())
                end
            end)
        else
            state().lights = {province=region:province_name(), owner=s.owner, expires=cm:turn_number()+5}
            refresh_province(region)
        end
    elseif event == "muster" then
        if s.phase ~= "muster" or (choice ~= 0 and choice ~= 1) then return false end
        if first then
            if key ~= "ulu_muster" then
                if faction:treasury() >= 2000 then return false end
                if (s.arrears or 0) < 2 then
                    s.arrears = (s.arrears or 0) + 1
                    apply_arrears(s, region)
                else
                    -- The raid callback closes the site only after a hostile
                    -- army exists. A blocked spawn must leave the offer intact.
                    fourth.deploy(s, region)
                end
                if active(s) then
                    s.request, s.retry = "muster", cm:turn_number() + 1
                end
                return true
            end
            if faction:treasury() < 2000 or not transform(s, "company") then return false end
            cm:treasury_mod(s.owner, -2000)
            refresh_province(region)
        else
            if not close(s) then return false end
            cm:set_public_order_of_province_for_region(s.key, math.min(100, region:public_order() + 25))
            cm:change_corruption_in_province_by(region:province_name(), "wh3_main_corruption_vampiric", -20, "events")
            local data = state()
            if not data.ledger_awarded then
                data.ledger_awarded = true
                cm:add_ancillary_to_faction(faction, "ulu_quartermasters_ledger", true)
            end
        end
    elseif event == "coach" then
        if s.phase ~= "coach" or s.count < 3 then return true end
        if not transform(s, first and "retinue" or "remains") then return false end
        if first then
            companions(s)
        else
            -- Only the faction which burned the coach earns the regiment.
            -- The other rewards belong to the building, whoever owns it.
            cm:change_corruption_in_province_by(region:province_name(), "wh3_main_corruption_vampiric", -100, "events")
            fourth.award(s)
        end
    elseif event == "investigate" then
        if not first then return extend(s, region, false) end
        if faction:treasury() < raid_price or not close(s) then return false end
        cm:treasury_mod(s.owner, -raid_price)
    elseif event == "rise" then
        if first then return extend(s, region, true) end
        return attack(s, region)
    end
    return true
end

-- At most one outstanding copy of a given dilemma per faction. Keep the
-- specific destination and branch in the save so a stale click cannot move it.
offer = function(s, region, event)
    if s.pending or s.retry and s.retry > cm:turn_number() then return end
    s.request = event
    local faction, id = region:owning_faction(), event
    if not faction:is_factions_turn() then return end
    -- A request arriving after FactionTurnEnd can otherwise be queued
    -- twice. The next tick would treat the first popup as a lost one.
    local ended = state().ended_on
    if ended and ended[s.owner] == cm:turn_number() then return end
    for _, other in pairs(state().sites) do
        if other.owner == s.owner and other.pending and other.request == event then return end
    end
    if event == "investigate" or event == "rise" then
        s.destination = destination(s, faction)
        if not s.destination then
            if event == "investigate" and faction:treasury() < raid_price then
                incident(region, "blocked")
                s.request = nil
                return
            end
            id = event .. (event == "rise" and "_no0" or "_no1")
        elseif event == "investigate" and faction:treasury() < raid_price then
            id = event .. "_no0"
        end
    elseif (event=="giant" and faction:treasury()<500) or (event=="renderers" and faction:treasury()<2000) then
        id = event .. "_no1"
    elseif event == "workshop" and faction:treasury() < endowment then
        id = event .. "_no0"
    elseif event == "dragon" and faction:treasury() < tithe then
        id = event .. "_no1"
    elseif event == "muster" and faction:treasury() < 2000 then
        id = s.arrears == 2 and "muster_last" or s.arrears == 1 and "muster_late" or "muster_no0"
    elseif event == "exchange" then
        id = exchange_menu(s)
    end
    s.pending, s.offered = "ulu_" .. id, cm:turn_number()
    cm:trigger_dilemma_with_targets(faction:command_queue_index(), s.pending, 0, 0, 0, 0, region:cqi(), 0)
end

local function chosen(context)
    local key, choice = context:dilemma(), context:choice()
    for _, s in pairs(state().sites) do
        if s.pending == key and context:faction():name() == s.owner then
            local region, event = active(s), s.request
            s.pending, s.request = nil, nil
            if not region then forget(s) return end
            if (event ~= "muster" and key:match("_no" .. choice .. "$")) or not resolve(s, region, event, choice, key) then
                s.retry, s.request = cm:turn_number() + 1, event
            end
            return
        end
    end
end

batch.offer = offer
