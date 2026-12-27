-- Expanded preview. The build appends this chunk to the original mod script.
local cooldown_key = "uncapped_unusual_locations_last_"
local conditions = {
    anywhere = function() return true end,
    old_port = old_port,
    ogres = function(region) return fought(state().ogres, region) end,
    blood = function(region) return fought(state().battles, region) and corruption(region, "vampiric") >= 20 end,
    red = function(region)
        return not region:is_province_capital() and heartlands(region)
            and (region:public_order() < 0 or corruption(region, "tzeentch") >= 10)
    end,
    port = function(region) return region:settlement():is_port() end,
    unrest = function(region) return region:public_order() < 0 end,
    settled = function(region) return region:public_order() >= 20 end,
    capital = function(region) return region:is_province_capital() end,
    minor = function(region) return not region:is_province_capital() end,
    ruins = function(region)
        local list = region:province():regions()
        for i = 0, list:num_items() - 1 do
            if list:item_at(i):is_abandoned() then return true end
        end
        return false
    end
}

for k, fn in pairs(batch.conditions) do conditions[k] = fn end

for k, fn in pairs(third.conditions) do conditions[k] = fn end

for k, fn in pairs(fourth.conditions) do conditions[k] = fn end

for k, fn in pairs(fifth.conditions) do conditions[k] = fn end

local function find_region(self, occupied)
    if cm:turn_number() < self.valid_from_turn then return end
    occupied = occupied or MINOR_CULT_REGIONS
    local world = cm:model():world():region_manager():region_list()
    local candidates = {}
    for i = 0, world:num_items() - 1 do
        local region = world:item_at(i)
        if not region:is_null_interface() and not region:is_abandoned() and not occupied[region:name()] then
            local faction = region:owning_faction()
            if not faction:is_null_interface() and faction:is_human() and faction:is_factions_turn()
                and fourth.permitted(self.ulu_type, faction:subculture())
                and (not self.valid_subcultures or self.valid_subcultures[faction:subculture()])
                and self.condition(region) and vacant(region:name()) then
                candidates[#candidates + 1] = region:name()
            end
        end
    end
    if #candidates > 0 and cm:model():random_percent(self.chance_if_valid) then
        return candidates[cm:random_number(#candidates)]
    end
end

local registered
local function install(context)
    if type(MINOR_CULT_LIST) ~= "table" or registered == MINOR_CULT_LIST then return end
    local function register(kind, first, chance, condition)
        local key = "mc_ulu_" .. kind
        local data = {status = 0, region_key = "", event_cooldown = 0, event_triggers = 0}
        if context then data = cm:load_named_value("MinorCult_" .. key, data, context) end
        local cult = {
            key = key, ulu_type = kind, slot_key = slots[kind], intro_incident_key = "ulu_intro_" .. kind,
            valid_subcultures = allowed[kind],
            creation_event = function(_, name) start(kind, cm:get_region(name)) return true end,
            valid_from_turn = first, chance_if_valid = chance, complete_on_removal = true,
            saved_data = data, is_valid = find_region, condition = condition
        }
        catalogue[kind] = cult
        MINOR_CULT_LIST[#MINOR_CULT_LIST + 1] = {key = key, cult = cult}
    end
    -- CATALOGUE
    registered = MINOR_CULT_LIST
end

-- CA's own save/load callbacks iterate the live list. If the list only becomes
-- available during loading, restore the extra records from the same save keys.
install()
cm:add_loading_game_callback(install)

local function eligible_turn(context)
    local f = context:faction()
    return f:is_human() and f:is_factions_turn() and cm:turn_number() >= 5
end

-- Estimate the remaining pool without rolling any location's own chance.
-- Settlement requirements still apply when each location is tested.
local function unused(subculture)
    local total, available, turn = 0, 0, cm:turn_number()
    for _, item in ipairs(MINOR_CULT_LIST) do
        local cult = item.cult
        if cult.saved_data.status == 0 then
            total = total + 1
            if subculture and fourth.permitted(cult.ulu_type, subculture) and (not cult.valid_from_turn or turn >= cult.valid_from_turn)
                and (not cult.valid_subcultures or cult.valid_subcultures[subculture]) then
                available = available + 1
            end
        end
    end
    return total, available
end

local function bonus_chance(available)
    if available > 30 then return 4 end
    if available > 20 then return 8 end
    return 12
end

local function extra_pass()
    -- Use the normal pool and the original placement functions. Shuffle indices
    -- so the extra pass never changes the order CA uses for follow-up events.
    local candidates = {}
    for i, item in ipairs(MINOR_CULT_LIST) do
        if item.cult.saved_data.status == 0 then candidates[#candidates + 1] = i end
    end
    cm:shuffle_table(candidates)
    for _, i in ipairs(candidates) do
        local key = MINOR_CULT_LIST[i].cult:is_valid(MINOR_CULT_REGIONS)
        if key and not MINOR_CULT_REGIONS[key] and vacant(key) and spawn_minor_cult(key, i) then return true end
    end
    return false
end

cm:add_pre_first_tick_callback(function()
    install()
    if not registered or type(MINOR_CULT_REGIONS) ~= "table" then return end
    local faction = cm:get_faction(owner)
    if not faction or faction:is_null_interface() then return end

    local event = "FactionBeginTurnPhaseNormal"
    local count, available, blocked, deferred
    core:add_listener("ulu_before_roll", event, eligible_turn, function(context)
        count, available = unused(context:faction():subculture())
        local turn = cm:turn_number()
        local last = cm:get_saved_value(cooldown_key .. context:faction():name())
        blocked = last and turn <= last + 1
        if blocked then
            -- CA's local cooldown does not see bonus placements or survive a
            -- reload. Defer only unused types for the duration of its check.
            deferred = {}
            for _, entry in ipairs(MINOR_CULT_LIST) do
                local cult = entry.cult
                if cult.saved_data.status == 0 and cult.valid_from_turn and cult.valid_from_turn <= turn then
                    deferred[cult] = cult.valid_from_turn
                    cult.valid_from_turn = turn + 1
                end
            end
        end
    end, true)

    cm:add_post_first_tick_callback(function()
        core:add_listener("ulu_after_roll", event, eligible_turn, function(context)
            if deferred then
                for cult, first in pairs(deferred) do cult.valid_from_turn = first end
                deferred = nil
            end
            if blocked or not available or available == 0 then return end
            local placed = unused() < count
            if not placed and cm:model():random_percent(bonus_chance(available)) then placed = extra_pass() end
            if placed then cm:set_saved_value(cooldown_key .. context:faction():name(), cm:turn_number()) end
        end, true)
    end)
end)
