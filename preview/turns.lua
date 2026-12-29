local function lord_in(c, region)
    return cm:char_is_general_with_army(c) and c:has_region() and c:region():name() == region:name()
end

local function bless(s, region)
    local legs, wins = "wh2_main_trait_sea_legs", "wh2_main_trait_wins_at_sea"
    local eligible = {}
    each(region:owning_faction():character_list(), function(c)
        if cm:char_is_general_with_army(c) and c:has_region() and c:region():province_name() == region:province_name()
            and (c:trait_level(legs) < 1 or c:trait_level(wins) < 3) then
            eligible[#eligible + 1] = c
        end
    end)
    if #eligible == 0 then return end
    local lord = eligible[cm:random_number(#eligible)]
    for _, pair in ipairs({{legs, 8}, {wins, 9}}) do
        local missing = pair[2] - lord:trait_points(pair[1])
        if missing > 0 then cm:force_add_trait(cm:char_lookup_str(lord), pair[1], true, missing) end
    end
    if lord:trait_level(legs) == 1 and lord:trait_level(wins) == 3 and close(s) then
        -- FirstTargetName in the blessing must resolve to the recipient alone.
        cm:trigger_incident_with_targets(lord:faction():command_queue_index(),
            "ulu_stromfels", 0, 0, lord:command_queue_index(), 0, 0, 0)
    end
end

local immune = {wh_main_chs_chaos = true, wh_dlc08_nor_norsca = true, wh_dlc03_bst_beastmen = true,
    wh3_main_dae_daemons = true, wh3_main_tze_tzeentch = true, wh3_dlc23_chd_chaos_dwarfs = true}
local function observatory(region)
    if corruption(region, "tzeentch") >= 50 then
        each(region:owning_faction():character_list(), function(lord)
            if lord_in(lord, region) then
                force_effect(lord, "winds", 5, {{"wh3_main_effect_winds_of_magic_pool_cap", 30}})
            end
        end)
    end
    if not cm:model():random_percent(alignment) then return end
    region_effect(region, "alignment", 1, {
        {"wh3_main_effect_corruption_tzeentch_buildings_bad", "region_to_region_own", 100}})
    local trait = "wh3_main_trait_corrupted_tzeentch"
    each(region:characters_in_region(), function(lord)
        if lord_in(lord, region) and not immune[lord:faction():culture()] and not lord:has_trait(trait) then
            cm:force_add_trait(cm:char_lookup_str(lord), trait, true, 20 - lord:trait_points(trait))
        end
    end)
end

local function enemy(s, region, lord)
    if not s.decided and lord_in(lord, region) and lord:faction():at_war_with(region:owning_faction()) then
        offer(s, region, "lanterns")
    end
end

local function road(s, region, turn)
    s.unrest = region:public_order() < 0 and (s.unrest or 0) + 1 or 0
    if s.unrest >= 2 then
        if close(s) then incident(region, "walkout") end
        return
    end
    if turn < (s.dark_until or 0) then return end
    local effects = {{"wh_main_effect_force_all_campaign_movement_range", 30}}
    if region:public_order() >= 50 then
        effects[2] = {"wh_main_effect_force_army_campaign_ambush_defence_success_chance", 50}
    end
    each(region:owning_faction():character_list(), function(lord)
        if lord_in(lord, region) then force_effect(lord, "road", 1, effects) end
    end)
    if not s.decided then each(region:characters_in_region(), function(c) enemy(s, region, c) end) end
end

local function afloat(s, region, faction)
    if not s.sea then s.sea = harbour(region) end
    if not s.sea then return end
    each(faction:military_force_list(), function(force)
        if not force:has_general() then return end
        local lord = force:general_character()
        if not lord:is_at_sea() or not lord:has_sea_region() or lord:in_port()
            or lord:region_data():key() ~= s.sea or batch.sheltered(lord) then return end
        each(force:unit_list(), function(unit)
            local health = unit:percentage_proportion_of_full_strength()
            local floor = unit:uses_hitpoints_in_campaign() and 1 or health * 0.501
            local target = math.max(floor, health - attrition)
            if target < health then cm:set_unit_hp_to_unary_of_maximum(unit, target / 100) end
        end)
    end)
end

local function settle(s, region)
    if s.count >= 3 or not conditions.ruins(region) then
        if s.count > 0 then offer(s, region, "exchange")
        elseif close(s) then incident(region, "empty") end
    end
end

local function tick(s, region, turn)
    if s.started >= turn or s.last == turn then return end
    s.last = turn
    -- WH3 can discard a queued popup at a turn boundary. Retry the same
    -- decision, never the chance roll that opened it.
    if s.pending and s.offered < turn then s.pending = nil end
    if s.phase == "lanterns" then
        road(s, region, turn)
        if state().sites[s.key] ~= s then return end
    end
    fifth.tick(s,region,turn)
    if state().sites[s.key] ~= s then return end
    if s.request and s.request ~= "dragon" and s.request ~= "workshop" then return offer(s, region, s.request) end
    batch.tick(s, region, turn)
    third.tick(s, region, turn)
    fourth.tick(s, region, turn)
    sixth.tick(s, region, turn)
    seventh.tick(s,region,turn)
    if s.phase == "loaf" and region:public_order() >= 25 then
        offer(s, region, "loaf")
    elseif s.phase == "free" and turn >= s.due then
        takeover(s, region)
    elseif s.phase == "exchange" then
        settle(s, region)
    elseif s.phase == "observatory" then
        observatory(region)
    elseif s.phase == "muster" and turn >= s.started + 5 then
        offer(s, region, "muster")
    elseif s.phase == "stromfels" then
        bless(s, region)
    elseif s.phase == "scrap" and cm:model():random_percent(s.count) then
        if transform(s, "launcher") then incident(region, "launcher") end
    elseif s.phase == "retinue" and (s.paid or 0) < 3 then
        companions(s)
    elseif s.phase == "crown" and not s.spent and cm:model():random_percent(2) then
        offer(s, region, "rise")
    end
end

local function turn_start(context)
    local faction, turn = context:faction(), cm:turn_number()
    local data, name = state(), faction:name()
    if data.turns[name] == turn then return end
    data.turns[name] = turn
    if data.raids and data.raids[name] and not data.raids[name].doom then
        order_attack(faction, data.raids[name])
        data.raids[name] = nil
    end
    third.begin(faction, turn)
    fourth.begin(faction, turn)
    sixth.begin(faction)
    seventh.begin(faction,turn)
    visit(function(s, region)
        if s.phase == "beacon" then afloat(s, region, faction) end
        if s.owner == name then tick(s, region, turn) end
    end)
    if data.lights and turn >= data.lights.expires then data.lights = nil end
    if data.field_effects then
        each(faction:military_force_list(), function(force)
            if force:has_general() then refresh_lord(force:general_character()) end
        end)
    end
    if faction:is_human() then
        for _, history in ipairs({data.battles, data.ogres}) do
            for key, when in pairs(history) do if when + recent < turn then history[key] = nil end end
        end
    end
end

local function investigate(context)
    local faction = context:faction()
    each(faction:character_list(), function(c)
        if c:has_region() and cm:char_is_agent(c) and not c:is_embedded_in_military_force() then
            local s = state().sites[c:region():name()]
            if s and s.owner == faction:name() and s.phase == "crown" and not s.pending and active(s) then
                -- Defer the popup until the player is in control. This request
                -- takes priority over the automatic check at that turn start.
                s.request = "investigate"
            end
        end
    end)
end

local function result(context)
    local pb, data = cm:model():pending_battle(), state()
    if not pb:has_been_fought() or data.counted then return end
    data.counted = true
    seventh.battle(pb)
    local region = pb:region_data():region()
    if region:is_null_interface() then fourth.sea_battle(pb,cm:turn_number()) return end
    local key, turn = region:name(), cm:turn_number()
    data.battles[key] = turn
    batch.battle(pb, region, turn)
    third.battle(pb, region, turn)
    sixth.battle(pb,region,turn)
    local ogres = "wh3_main_sc_ogr_ogre_kingdoms"
    if cm:pending_battle_cache_subculture_is_attacker(ogres) or cm:pending_battle_cache_subculture_is_defender(ogres) then
        data.ogres[key] = turn
    end
    visit(function(s, site)
        if region:province_name() ~= site:province_name() then return end
        local won = cm:pending_battle_cache_faction_won_battle(s.owner)
        if s.phase == "scrap" then
            s.count = math.min(100, s.count + 1)
            progress(s, site)
        elseif s.phase == "exchange" and won and not s.request then
            s.count = math.min(3, s.count + 1)
            progress(s, site)
            settle(s, site)
        elseif s.key == key and s.phase == "coach" and not s.request then
            s.count = math.min(3, s.count + 1)
            progress(s, site)
            if s.count >= 3 then offer(s, site, "coach") end
        elseif s.key == key and s.phase == "dancers" and cm:pending_battle_cache_faction_is_defender(s.owner)
            and (pb:has_contested_garrison() or pb:siege_battle() or pb:battle_type() == "settlement_standard") then
            if close(s) then incident(site, "farewell") end
        elseif s.key == key and s.phase == "muster" and won and cm:pending_battle_cache_faction_is_defender(s.owner)
            and (pb:has_contested_garrison() or pb:siege_battle() or pb:battle_type() == "settlement_standard") then
            offer(s, site, "muster")
        end
    end)
end
