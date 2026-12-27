-- CA calls Unusual Locations "minor cults". Only their own foreign slot
-- manager counts. A Skaven undercity or allied outpost can share the region.
local owner = "wh3_main_rogue_minor_cults"
local pawnbroker = "mc_peg_street_pawnshop"
local extra = "mc_purple_hand_extra"

local function vacant(key)
    local region = cm:get_region(key)
    if not region or region:is_null_interface() then return false end
    local manager = region:foreign_slot_manager_for_faction(owner)
    return manager and manager:is_null_interface()
end

local function retire(data)
    -- Never reset a used type to NOT_STARTED (0). A scripted removal can
    -- leave STARTED (1) behind if there was no player demolition event.
    data.status = -1
    data.region_key = ""
end

local function reconcile()
    local regions = MINOR_CULT_REGIONS
    for _, entry in ipairs(MINOR_CULT_LIST) do
        local cult = entry.cult
        local data = cult and cult.saved_data
        local key = data and data.region_key
        if key and key ~= "" and cult.slot_key and cult.slot_key:match("^wh3_main_slot_set_minor_cult_%d+$") then
            if regions[key] == entry.key and vacant(key) then
                if data.status == -1 or data.status == 1 then
                    -- Vanilla's ownership listener searches by region_key.
                    -- Clear both links so it cannot find a previous occupant.
                    retire(data)
                    regions[key] = nil
                elseif entry.key == pawnbroker and data.status == 2 then
                    -- EVENTS_ONLY still needs the origin for the peg leg story.
                    regions[key] = nil
                end
            elseif entry.key == pawnbroker and data.status == -1 and regions[key] ~= entry.key then
                data.region_key = ""
            end
        end
    end

    -- The Purple Hand's secondary hideouts have no individual saved_data.
    for key, kind in pairs(regions) do
        if kind == extra and vacant(key) then regions[key] = nil end
    end
end

cm:add_pre_first_tick_callback(function()
    if type(MINOR_CULT_LIST) ~= "table" or type(MINOR_CULT_REGIONS) ~= "table" then return end
    local faction = cm:get_faction(owner)
    if not faction or faction:is_null_interface() then return end

    -- Register before CA's first-tick listeners. By the next placement check
    -- vanilla removal rewards, dilemmas and effect cleanup have already run.
    core:add_listener("uncapped_unusual_locations_placement", "FactionBeginTurnPhaseNormal",
        function(context)
            local f = context:faction()
            return f:is_human() and f:is_factions_turn()
        end, reconcile, true)

    -- End the former owner's outstanding story on transfer, before CA looks
    -- up the current occupant. Never redirect the story to the conqueror.
    for _, entry in ipairs(MINOR_CULT_LIST) do
        if entry.key == pawnbroker and entry.cult then
            local pawn = entry.cult
            core:add_listener("uncapped_unusual_locations_pawnbroker", "RegionFactionChangeEvent",
                function(context)
                    local data = pawn.saved_data
                    return data and data.region_key == context:region():name()
                        and MINOR_CULT_REGIONS[data.region_key] ~= pawnbroker
                        and (data.status == 2 or data.status == -1)
                end, function() retire(pawn.saved_data) end, true)
            break
        end
    end
end)

cm:add_post_first_tick_callback(function()
    -- Repair existing saves only after vanilla has initialised the locations.
    if type(MINOR_CULT_LIST) == "table" and type(MINOR_CULT_REGIONS) == "table" then
        local faction = cm:get_faction(owner)
        if faction and not faction:is_null_interface() then reconcile() end
    end
end)
