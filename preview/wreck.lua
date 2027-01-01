-- The Wretched Wreck
do
    local coast = "wh2_dlc11_sc_cst_vampire_coast"
    local cove = "wh2_dlc11_slot_set_pirate_cove"
    local action = "wh2_dlc11_agent_action_dignitary_hinder_settlement_establish_pirate_cove"
    local exhausted = "wh_dlc11_bundle_agent_action_dignitary_hinder_settlement_success_actor"
    local security = "wh_main_bundle_agent_action_dignitary_hinder_settlement_success_target"
    local recent = "wh2_dlc11_bundle_pirate_cove_created"
    local captains = {
        wh2_dlc11_cst_fleet_captain_death=true, wh2_dlc11_cst_fleet_captain_deep=true,
        wh2_dlc11_cst_fleet_captain_vampires=true, wh3_dlc29_cst_vampire_fleet_captain_undeath=true
    }

    local function admiral(f)
        return f:subculture() == coast and not f:is_dead()
    end

    local selected, button, request
    local function hide()
        if button then button:SetVisible(false) end
        request = nil
    end

    -- WH3 updates the viewer's visible-region and visible-character lists.
    -- Do not mark individual characters, expose an ambush or reset shroud.
    local function sight(region, faction)
        if not faction then
            each(cm:model():world():faction_list(), function(other)
                if admiral(other) then sight(region, other) end
            end)
            return
        end
        each(region:province():regions(), function(r)
            cm:make_region_visible_in_shroud(faction:name(), r:name())
        end)
    end

    -- Lokhir's own listener counts names in this campaign-local list when
    -- updating his Black Ark pool. Never touch an entry we did not add.
    local added = {}
    local function major_port(r)
        local arks = lohkir_arks
        if not arks or not arks.major_port_list or arks.faction_key ~= r:owning_faction():name()
            or not r:is_province_capital() or r:settlement():is_port() then return end
        for _, key in ipairs(arks.major_port_list) do if key == r:name() then return end end
        table.insert(arks.major_port_list, r:name())
        added[r:name()] = arks.major_port_list
    end

    function batch.lose_harbour(key)
        hide()
        cm:remove_effect_bundle_from_region("ulu_wreck_harbour", key)
        local ports = added[key]
        if not ports then return end
        added[key] = nil
        for i, name in ipairs(ports) do
            if name == key then table.remove(ports, i) return end
        end
    end

    function batch.harbour(r)
        major_port(r)
        if not r:has_effect_bundle("ulu_wreck_harbour") then
            cm:apply_effect_bundle_to_region("ulu_wreck_harbour", r:name(), 0)
        end
        sight(r)
    end

    local function wreck(r)
        if not r or r:is_null_interface() then return end
        local s = state().sites[r:name()]
        if s and s.kind == "wreck" and active(s) then return s end
    end

    -- Both vanilla campaign groups test ON_SEA. Only offer the substitute
    -- in an inland settlement. A rival admiral can have a separate Cove.
    local function available(r, f)
        return admiral(f) and f:is_factions_turn() and wreck(r) and not r:settlement():is_port()
            and r:owning_faction():name() ~= f:name() and not r:is_untargetable()
            and r:foreign_slot_manager_for_faction(f:name()):is_null_interface()
    end

    local function quote(c, r)
        if not c or c:is_null_interface() or c:is_wounded() or not available(r, c:faction()) then return end
        local s = wreck(r)
        local haul = s.haul
        if haul and haul.turn == cm:turn_number() and haul.lord == c:command_queue_index()
            and haul.pirate == c:faction():name() and cm:char_is_general_with_army(c) then
            return haul.price, "sack"
        end
        if not captains[c:character_subtype_key()] or c:is_embedded_in_military_force()
            or not c:has_region() or c:region():name() ~= s.key or c:is_at_sea()
            or c:performed_action_this_turn() or c:has_effect_bundle(exhausted)
            or c:action_points_remaining_percent() <= 0 or not c:can_reach_settlement(r:settlement()) then return end
        -- Measured at levels 1–5. A completed tier-zero chain also counts
        -- as one. The action-specific modifier includes both Coast bundles.
        local base = 375
        each(r:slot_list(), function(slot)
            if slot:has_building() then base = base + 50 * math.max(1, slot:building():building_level()) end
        end)
        local mod = c:bonus_values():agent_action_value(action, "cost_mod")
        return math.max(0, math.floor(base * (100 + mod) / 100)), "captain"
    end

    local function establish(c, r, faction_id, route, agreed)
        local cost, how = quote(c, r)
        if not cost or cost ~= agreed or route ~= how then return end
        local f = c:faction()
        if f:command_queue_index() ~= faction_id or f:treasury() < cost then return end
        cm:add_foreign_slot_set_to_region_for_faction(faction_id, r:cqi(), cove)
        local m = r:foreign_slot_manager_for_faction(f:name())
        if m:is_null_interface() or m:slot_set_key() ~= cove or m:slots():num_items() == 0 then return end
        cm:treasury_mod(f:name(), -cost)
        if how == "sack" then
            wreck(r).haul = nil
        else
            local lookup = cm:char_lookup_str(c)
            cm:zero_action_points(lookup)
            cm:apply_effect_bundle_to_character(exhausted, c, 15)
            cm:apply_effect_bundle_to_faction_province(security, r, 1)
            if f:has_effect_bundle(recent) then cm:remove_effect_bundle(recent, f:name()) end
            cm:apply_effect_bundle(recent, f:name(), 15)
            cm:add_agent_experience(lookup, 1000, false)
        end
        return true
    end

    -- The button is local. Price, actor, site, funds and timing are checked
    -- again on every client before any campaign state changes.
    local function show(c, r)
        if c:faction():name() ~= cm:get_local_faction_name(true) then return end
        local cost, how = quote(c, r)
        if not cost then return end
        local poor = c:faction():treasury() < cost
        button = button or core:get_or_create_component("ulu_wreck_cove",
            "ui/templates/square_medium_text_tab_toggle", core:get_ui_root())
        button:SetDockingPoint(2)
        button:SetDockOffset(0, 92)
        button:SetCanResizeWidth(true)
        button:SetCanResizeHeight(true)
        button:Resize(340, 36, true)
        local label = "Establish a Pirate Cove  ·  " .. cost .. " gold"
        for _, state_name in ipairs({"active", "hover", "down", "inactive"}) do
            button:SetState(state_name)
            button:SetStateText(label, "")
        end
        button:SetState(poor and "inactive" or "active")
        button:SetVisible(true)
        local tip = how == "sack" and "Spend half the spoils of this sack to establish a Pirate Cove at the Wretched Wreck this turn."
            or "Establish a Pirate Cove at the Wretched Wreck. Uses all remaining movement. This Hero must rest for 15 turns. Further Coves will cost more during this time."
        button:SetTooltipText(poor and "Insufficient funds." or tip, "", true)
        if not poor then
            request = {c:faction():command_queue_index(),
                table.concat({"ulu_wreck", c:command_queue_index(), r:name(), how, cost}, ":")}
        end
    end

    local function consider(c, r)
        if c:faction():is_human() then
            if c:faction():name() == cm:get_local_faction_name(true) then hide() show(c, r) end
        else
            local cost, how = quote(c, r)
            if cost then establish(c, r, c:faction():command_queue_index(), how, cost) end
        end
    end

    local function inspect(c)
        if not c or c:is_null_interface() or not admiral(c:faction()) then return end
        if c:has_region() then consider(c, c:region())
        elseif c:faction():name() == cm:get_local_faction_name(true) then hide() end
    end

    local function check_sites(f, changed)
        for _, s in pairs(state().sites) do
            if s.kind == "wreck" then
                local r = active(s)
                if r and changed then
                    if changed:province_name() == r:province_name() then sight(r) end
                elseif r and f then
                    sight(r, f)
                    if not f:is_human() and available(r, f) then
                        each(f:character_list(), function(c)
                            if captains[c:character_subtype_key()] then consider(c, r) end
                        end)
                    end
                elseif r then batch.harbour(r) end
            end
        end
    end

    function batch.listen_wreck()
        check_sites()
        local function present()
            local record = catalogue.wreck.saved_data
            return state().sites[record.region_key] ~= nil
        end
        local function on(event, test, fn)
            core:add_listener("ulu_wreck_" .. event, event, test, fn, true)
        end
        on("FactionTurnStart", function(ctx) return present() and admiral(ctx:faction()) end,
            function(ctx) check_sites(ctx:faction()) end)
        on("RegionFactionChangeEvent", present, function(ctx) check_sites(nil, ctx:region()) end)
        on("CharacterSelected", present, function(ctx)
            local c = ctx:character()
            if c:is_null_interface() or not admiral(c:faction()) or not c:faction():is_human() then return end
            selected = c:command_queue_index()
            inspect(c)
        end)
        on("CharacterFinishedMovingEvent", present, function(ctx)
            local c = ctx:character()
            if not c:is_null_interface() and admiral(c:faction())
                and (selected == c:command_queue_index() or not c:faction():is_human()) then
                inspect(c)
            end
        end)
        on("CharacterDeselected", true, function() selected = nil hide() end)
        on("FactionTurnEnd", true, function() selected = nil hide() end)
        on("CharacterSackedSettlement", present, function(ctx)
            local c, r = ctx:character(), ctx:garrison_residence():region()
            if not available(r, c:faction()) then return end
            local s = wreck(r)
            s.haul = {lord=c:command_queue_index(), pirate=c:faction():name(),
                turn=cm:turn_number(), price=math.ceil(ctx:loot()/2)}
            if c:faction():is_human() then
                cm:callback(function()
                    local lord = s.haul and cm:get_character_by_cqi(s.haul.lord)
                    if lord and not lord:is_null_interface() and active(s) then consider(lord, r) end
                end, 0.5)
            else
                consider(c, r)
            end
        end)
        on("ComponentLClickUp", function(ctx) return request and ctx.string == "ulu_wreck_cove" end,
            function()
                local order = request
                hide()
                CampaignUI.TriggerCampaignScriptEvent(order[1], order[2])
            end)
        on("UITrigger", function(ctx) return ctx:trigger():match("^ulu_wreck:") ~= nil end,
            function(ctx)
                local id, key, how, amount = ctx:trigger():match("^ulu_wreck:(%d+):([%w_]+):(%a+):(%d+)$")
                if id and state().sites[key] then
                    establish(cm:get_character_by_cqi(tonumber(id)), cm:get_region(key),
                        ctx:faction_cqi(), how, tonumber(amount))
                end
            end)
    end
end
