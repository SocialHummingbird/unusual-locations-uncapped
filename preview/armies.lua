-- Province-wide effects from a region can be counted twice in a divided
-- province. Use one bundle per army. Stealth and loot belong on the Lord.
local ambush = "wh_main_effect_force_army_campaign_ambush_attack_success_chance"
local stealth = "wh2_dlc16_effect_stealth_bonus"
local loot = "wh_main_effect_force_all_campaign_post_battle_loot_mod"
local lord_scope = "force_to_general_own"
local field_bonuses = {
    camp = {{ambush, 10}, {stealth, 1, lord_scope}},
    light = {{ambush, -30}, {stealth, -5, lord_scope}},
    salvage = {{loot, 50, lord_scope}},
    company_winds = {{"wh3_main_effect_winds_of_magic_pool_cap", 10}}
}

local function refresh_lord(lord)
    if not lord or lord:is_null_interface() or not cm:char_is_general_with_army(lord) then return end
    batch.refresh(lord)
    fourth.refresh(lord)
    fifth.refresh(lord)
    sixth.refresh(lord)
    seventh.refresh(lord)
    local data, faction, force = state(), lord:faction(), lord:military_force()
    local province = lord:has_region() and lord:region():province_name()
    local bonuses = {}
    if province then
        local lights = data.lights
        if lights and lights.province == province and cm:turn_number() < lights.expires then
            local host = cm:get_faction(lights.owner)
            if host and not host:is_null_interface() and faction:at_war_with(host) then
                bonuses.light = lights.expires - cm:turn_number()
            end
        end
        for _, s in pairs(data.sites) do
            if s.phase == "company" and faction:subculture() == "wh_main_sc_vmp_vampire_counts" then
                local home = active(s)
                if home and home:province_name() == province then bonuses.company_winds = 0 end
            elseif s.phase == "crown" or s.phase == "exchange" and faction:name() == s.owner then
                local home = active(s)
                if home and home:province_name() == province then
                    bonuses[s.phase == "crown" and "camp" or "salvage"] = 0
                end
            end
        end
    end
    for _, key in ipairs({"camp", "light", "salvage", "company_winds"}) do
        local applied = force:has_effect_bundle("ulu_" .. key)
        if bonuses[key] and not applied then
            force_effect(lord, key, bonuses[key], field_bonuses[key])
        elseif applied and not bonuses[key] then
            cm:remove_effect_bundle_from_force("ulu_" .. key, force:command_queue_index())
        end
    end
end

refresh_province = function(region)
    state().field_effects = true
    each(region:province():regions(), function(other)
        each(other:characters_in_region(), refresh_lord)
    end)
end
